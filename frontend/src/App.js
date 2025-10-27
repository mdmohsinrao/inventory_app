import React, {useEffect, useState} from 'react';
import axios from 'axios';
import { Doughnut } from 'react-chartjs-2';
import { Chart as ChartJS, ArcElement, Tooltip, Legend } from 'chart.js';
ChartJS.register(ArcElement, Tooltip, Legend);

export default function App(){
  const [summary, setSummary] = useState(null);
  useEffect(()=>{
    axios.get(process.env.REACT_APP_API_BASE + '/summary/')
      .then(r=>setSummary(r.data.data))
      .catch(e=>console.error(e));
  },[]);
  if(!summary) return <div className="container p-4">Loading dashboard...</div>;
  const data = {
    labels: ['Total Materials','Low Stock','Pending POs','Suppliers'],
    datasets: [{ data: [summary.total_materials, summary.low_stock, summary.pending_pos, summary.total_suppliers] }]
  };
  return (
    <div className="container p-4">
      <h1>Smart Dashboard (React)</h1>
      <div className="row g-3 mb-3">
        <div className="col-md-3"><div className="card p-3"><h6>Total Suppliers</h6><h3>{summary.total_suppliers}</h3></div></div>
        <div className="col-md-3"><div className="card p-3"><h6>Total Materials</h6><h3>{summary.total_materials}</h3></div></div>
        <div className="col-md-3"><div className="card p-3"><h6>Low Stock</h6><h3>{summary.low_stock}</h3></div></div>
        <div className="col-md-3"><div className="card p-3"><h6>Pending POs</h6><h3>{summary.pending_pos}</h3></div></div>
      </div>
      <div className="row">
        <div className="col-md-8"><Doughnut data={data} /></div>
        <div className="col-md-4">
          <h5>Quick Actions</h5>
          <a href="/materials/" className="btn btn-primary mb-2">View Materials (Server)</a><br/>
          <a href="/export/materials/csv/" className="btn btn-secondary">Export CSV</a>
        </div>
      </div>
    </div>
  );
}
