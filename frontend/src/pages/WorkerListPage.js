import React, { useState, useEffect } from 'react';
import { useParams, useNavigate, useSearchParams } from 'react-router-dom';
import axios from 'axios';
import { ArrowLeft, Filter } from 'lucide-react';
import WorkerCard from '../components/WorkerCard';

const BACKEND_URL = process.env.REACT_APP_BACKEND_URL;
const API = `${BACKEND_URL}/api`;

const WorkerListPage = () => {
  const { categoryId } = useParams();
  const [searchParams] = useSearchParams();
  const navigate = useNavigate();
  const [workers, setWorkers] = useState([]);
  const [categoryName, setCategoryName] = useState('');
  const [loading, setLoading] = useState(true);
  const searchQuery = searchParams.get('search');

  useEffect(() => {
    fetchWorkers();
  }, [categoryId, searchQuery]);

  const fetchWorkers = async () => {
    try {
      setLoading(true);
      const params = {};
      
      if (categoryId && categoryId !== 'all') {
        params.categoryId = categoryId;
        // Fetch category name
        const catResponse = await axios.get(`${API}/service-categories`);
        const category = catResponse.data.find(c => c.serviceCategoryId === categoryId);
        if (category) setCategoryName(category.serviceName);
      }
      
      if (searchQuery) {
        params.search = searchQuery;
        setCategoryName('Search Results');
      }
      
      params.city = 'Omerga';
      
      const response = await axios.get(`${API}/workers`, { params });
      setWorkers(response.data);
    } catch (error) {
      console.error('Error fetching workers:', error);
    } finally {
      setLoading(false);
    }
  };

  const handleWorkerClick = (workerId) => {
    navigate(`/worker/${workerId}`);
  };

  return (
    <div className="min-h-screen bg-slate-50">
      {/* Header */}
      <header className="sticky top-0 z-50 bg-white border-b border-slate-200">
        <div className="p-4">
          <div className="flex items-center gap-3">
            <button
              data-testid="back-button"
              onClick={() => navigate('/')}
              className="p-2 hover:bg-slate-100 rounded-full transition-colors"
            >
              <ArrowLeft className="w-6 h-6 text-slate-700" />
            </button>
            <div className="flex-1">
              <h1 className="text-xl font-bold text-slate-900" style={{ fontFamily: 'Outfit, sans-serif' }}>
                {categoryName || 'Workers'}
              </h1>
              <p className="text-sm text-slate-600">{workers.length} professionals available</p>
            </div>
          </div>
        </div>
      </header>

      {/* Main Content */}
      <main className="p-4">
        {loading ? (
          <div className="flex flex-col gap-3">
            {[1, 2, 3, 4].map((i) => (
              <div key={i} className="bg-white rounded-xl border border-slate-100 shadow-sm p-4 h-32 animate-pulse" />
            ))}
          </div>
        ) : workers.length === 0 ? (
          <div className="text-center py-12">
            <p className="text-slate-600 text-lg">No workers found</p>
            <button
              data-testid="go-home-button"
              onClick={() => navigate('/')}
              className="mt-4 px-6 py-3 bg-orange-500 text-white font-bold rounded-full hover:bg-orange-600 transition-colors"
            >
              Go Back Home
            </button>
          </div>
        ) : (
          <div className="flex flex-col gap-3">
            {workers.map((worker) => (
              <WorkerCard
                key={worker.workerId}
                worker={worker}
                onClick={() => handleWorkerClick(worker.workerId)}
              />
            ))}
          </div>
        )}
      </main>
    </div>
  );
};

export default WorkerListPage;