import os
import pandas as pd
import google.generativeai as genai
from flask import Flask, request, jsonify
from flask_cors import CORS
from sqlalchemy import create_engine, inspect
from dotenv import load_dotenv
from data_cleaner import clean_data # Import our cleaner

# --- Initialization ---
load_dotenv()
app = Flask(__name__)
CORS(app)

# --- Configuration ---
UPLOAD_FOLDER = 'uploads'
DATABASE_URI = 'sqlite:///data.db'
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
engine = create_engine(DATABASE_URI)
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

# --- Helper Functions ---
def get_database_schema(engine):
    inspector = inspect(engine)
    schema_info = "Here is the database schema:\n"
    for table_name in inspector.get_table_names():
        schema_info += f"Table '{table_name}':\n"
        columns = inspector.get_columns(table_name)
        for column in columns:
            schema_info += f"  - Column '{column['name']}' (Type: {column['type']})\n"
    return schema_info

# --- API Endpoints ---
@app.route('/upload', methods=['POST'])
def upload_file():
    if 'file' not in request.files:
        return jsonify({"error": "No file part"}), 400
    file = request.files['file']
    if file.filename == '' or not file.filename.endswith(('.xls', '.xlsx')):
        return jsonify({"error": "Invalid or no selected file"}), 400

    filepath = os.path.join(UPLOAD_FOLDER, file.filename)
    file.save(filepath)

    try:
        xls = pd.ExcelFile(filepath)
        table_names = []
        for sheet_name in xls.sheet_names:
            df = pd.read_excel(xls, sheet_name=sheet_name)
            
            # --- Advanced Data Cleaning ---
            df_cleaned = clean_data(df)
            
            table_name = f"data_{os.path.splitext(file.filename)[0]}_{sheet_name}".lower()
            table_name = re.sub(r'\W+', '', table_name) # Ensure table name is valid
            df_cleaned.to_sql(table_name, engine, if_exists='replace', index=False)
            table_names.append(table_name)

        return jsonify({
            "message": "File processed and cleaned successfully!",
            "tables_created": table_names,
            "schema": get_database_schema(engine)
        }), 200

    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/query', methods=['POST'])
def handle_query():
    data = request.get_json()
    question = data.get('question')
    if not question:
        return jsonify({"error": "No question provided"}), 400

    try:
        schema = get_database_schema(engine)
        
        prompt = f"""
        You are an expert data analyst. Given the database schema below, your task is to respond to the user's question by generating a comprehensive JSON object.

        Database Schema:
        ---
        {schema}
        ---

        User Question: "{question}"

        Based on the schema and the question, generate a JSON object with the following four keys:
        1. "query": A single, syntactically correct SQLite query to answer the question.
        2. "summary": A concise, one-sentence narrative summary of what the data likely reveals, written in plain English.
        3. "chart_type": The most appropriate chart type to visualize the result. Choose from "bar", "line", "pie", or "table". Choose "table" if no other chart is suitable.
        4. "chart_mapping": A JSON object specifying which columns to use for the chart's axes. It must have 'x_axis' and 'y_axis' keys. For pie charts, use 'labels' for the slices and 'values' for their sizes.

        Example Response Format:
        {{
          "query": "SELECT region, SUM(sales) as total_sales FROM data_sales_sheet1 GROUP BY region;",
          "summary": "This query calculates the total sales for each region.",
          "chart_type": "bar",
          "chart_mapping": {{
            "x_axis": "region",
            "y_axis": "total_sales"
          }}
        }}

        Ensure your response is ONLY the valid JSON object and nothing else.
        """

        model = genai.GenerativeModel('gemini-flash-latest')
        response = model.generate_content(prompt)
        
        # Clean the response to ensure it's valid JSON
        clean_response_text = response.text.strip().replace("```json", "").replace("```", "")
        ai_response = json.loads(clean_response_text)

        sql_query = ai_response.get("query")

        with engine.connect() as connection:
            result_df = pd.read_sql_query(sql_query, connection)
        
        result_json = result_df.to_dict(orient='records')

        return jsonify({
            "summary": ai_response.get("summary"),
            "chart_type": ai_response.get("chart_type"),
            "chart_mapping": ai_response.get("chart_mapping"),
            "data": result_json,
            "query": sql_query
        }), 200

    except Exception as e:
        # For debugging, print the error
        print(f"Error processing query: {e}")
        return jsonify({"error": f"An error occurred: {str(e)}"}), 500

# Remember to import json at the top of your file
import json
import re

if __name__ == '__main__':
    app.run(debug=True, port=5001) # Use a different port to avoid conflicts with React
