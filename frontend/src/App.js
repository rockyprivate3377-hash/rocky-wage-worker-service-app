import React from 'react';
import { BrowserRouter, Routes, Route } from 'react-router-dom';
import HomePage from './pages/HomePage';
import WorkerListPage from './pages/WorkerListPage';
import WorkerDetailPage from './pages/WorkerDetailPage';
import '@/App.css';

function App() {
  return (
    <div className="app-container">
      <BrowserRouter>
        <Routes>
          <Route path="/" element={<HomePage />} />
          <Route path="/workers/:categoryId" element={<WorkerListPage />} />
          <Route path="/worker/:workerId" element={<WorkerDetailPage />} />
        </Routes>
      </BrowserRouter>
    </div>
  );
}

export default App;