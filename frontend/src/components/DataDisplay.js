import React from 'react';
import { Bar, Line, Pie } from 'react-chartjs-2';
import { Chart as ChartJS, CategoryScale, LinearScale, BarElement, PointElement, LineElement, ArcElement, Title, Tooltip, Legend } from 'chart.js';

ChartJS.register(CategoryScale, LinearScale, BarElement, PointElement, LineElement, ArcElement, Title, Tooltip, Legend);

const DataDisplay = ({ analysis }) => {
    if (!analysis || !analysis.data) return <p>Your analysis will appear here...</p>;

    const { chart_type, chart_mapping, data, summary, query } = analysis;

    const renderChart = () => {
        const labels = data.map(item => item[chart_mapping.x_axis || chart_mapping.labels]);
        const values = data.map(item => item[chart_mapping.y_axis || chart_mapping.values]);

        const chartData = {
            labels,
            datasets: [{
                label: chart_mapping.y_axis || chart_mapping.values,
                data: values,
                backgroundColor: 'rgba(75, 192, 192, 0.6)',
                borderColor: 'rgba(75, 192, 192, 1)',
                borderWidth: 1,
            }]
        };

        switch (chart_type) {
            case 'bar':
                return <Bar data={chartData} options={{ responsive: true, plugins: { legend: { position: 'top' } } }} />;
            case 'line':
                return <Line data={chartData} options={{ responsive: true, plugins: { legend: { position: 'top' } } }} />;
            case 'pie':
                return <Pie data={chartData} options={{ responsive: true, plugins: { legend: { position: 'top' } } }} />;
            default:
                return renderTable();
        }
    };
    
    const renderTable = () => {
        if (data.length === 0) return <p>The query returned no results.</p>;
        const headers = Object.keys(data[0]);
        return (
            <table>
                <thead>
                    <tr>{headers.map(h => <th key={h}>{h}</th>)}</tr>
                </thead>
                <tbody>
                    {data.map((row, i) => (
                        <tr key={i}>{headers.map(h => <td key={h}>{row[h]}</td>)}</tr>
                    ))}
                </tbody>
            </table>
        );
    };

    return (
        <div className="analysis-container">
            <h3>Analysis</h3>
            <p className="summary">{summary}</p>
            <div className="chart-container">
                {chart_type !== 'table' ? renderChart() : renderTable()}
            </div>
            <div className="query-display">
                <strong>Generated SQL Query:</strong>
                <pre><code>{query}</code></pre>
            </div>
        </div>
    );
};

export default DataDisplay;