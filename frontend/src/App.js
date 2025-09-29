import React, { useState } from 'react';
import axios from 'axios';
import DataDisplay from './components/DataDisplay';
import './App.css';

const API_URL = 'http://localhost:5001';

function App() {
    const [file, setFile] = useState(null);
    const [fileName, setFileName] = useState('No file chosen');
    const [question, setQuestion] = useState('');
    const [analysis, setAnalysis] = useState(null);
    const [statusMessage, setStatusMessage] = useState('');
    const [isProcessing, setIsProcessing] = useState(false);

    const handleFileChange = (e) => {
        const selectedFile = e.target.files[0];
        if (selectedFile) {
            setFile(selectedFile);
            setFileName(selectedFile.name);
            setStatusMessage('');
        }
    };

    const handleUpload = async () => {
        if (!file) {
            setStatusMessage('Error: Please select a file first.');
            return;
        }
        setIsProcessing(true);
        setStatusMessage('Uploading and processing file...');
        
        const formData = new FormData();
        formData.append('file', file);
        
        try {
            const response = await axios.post(`${API_URL}/upload`, formData);
            setStatusMessage(`Success: ${response.data.message}`);
        } catch (error) {
            setStatusMessage(`Error: ${error.response?.data?.error || 'Upload failed.'}`);
        } finally {
            setIsProcessing(false);
        }
    };

    const handleAsk = async () => {
        if (!question) {
            setStatusMessage('Error: Please enter a question.');
            return;
        }
        setIsProcessing(true);
        setStatusMessage('Analyzing your question...');
        setAnalysis(null);

        try {
            const response = await axios.post(`${API_URL}/query`, { question });
            setAnalysis(response.data);
            setStatusMessage('');
        } catch (error) {
            setStatusMessage(`Error: ${error.response?.data?.error || 'Analysis failed.'}`);
        } finally {
            setIsProcessing(false);
        }
    };

    return (
        <div className="App">
            <header className="header">
                <h1>📊 AI Data Agent</h1>
                <p>Upload an Excel file, then ask complex business questions in natural language.</p>
            </header>

            <section className="upload-section">
                <h2>1. Upload Your Data</h2>
                <div className="file-input-wrapper">
                    <label htmlFor="file-upload" className="file-label">Choose Excel File</label>
                    <input id="file-upload" type="file" onChange={handleFileChange} accept=".xlsx, .xls" />
                    <span style={{ marginLeft: '15px' }}>{fileName}</span>
                </div>
                <button onClick={handleUpload} disabled={isProcessing || !file}>
                    {isProcessing ? 'Processing...' : 'Upload & Clean Data'}
                </button>
            </section>

            <section className="chat-section">
                <h2>2. Ask a Question</h2>
                <textarea
                    value={question}
                    onChange={(e) => setQuestion(e.target.value)}
                    placeholder="e.g., What is the total revenue per product category? Show me as a bar chart."
                    disabled={isProcessing}
                />
                <button onClick={handleAsk} disabled={isProcessing || !question}>
                    {isProcessing ? 'Thinking...' : 'Get Analysis'}
                </button>
            </section>

            {statusMessage && (
                <div className={`message ${statusMessage.startsWith('Error') ? 'error' : 'success'}`}>
                    {statusMessage}
                </div>
            )}
            
            <DataDisplay analysis={analysis} />
        </div>
    );
}

export default App;