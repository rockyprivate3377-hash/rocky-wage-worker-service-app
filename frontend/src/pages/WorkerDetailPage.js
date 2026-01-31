import React, { useState, useEffect } from 'react';
import { useParams, useNavigate } from 'react-router-dom';
import axios from 'axios';
import { ArrowLeft, Phone, MessageCircle, MapPin, Star, BadgeCheck, Award } from 'lucide-react';

const BACKEND_URL = process.env.REACT_APP_BACKEND_URL;
const API = `${BACKEND_URL}/api`;

const WorkerDetailPage = () => {
  const { workerId } = useParams();
  const navigate = useNavigate();
  const [worker, setWorker] = useState(null);
  const [reviews, setReviews] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetchWorkerDetails();
    fetchReviews();
  }, [workerId]);

  const fetchWorkerDetails = async () => {
    try {
      const response = await axios.get(`${API}/workers/${workerId}`);
      setWorker(response.data);
    } catch (error) {
      console.error('Error fetching worker details:', error);
    } finally {
      setLoading(false);
    }
  };

  const fetchReviews = async () => {
    try {
      const response = await axios.get(`${API}/workers/${workerId}/reviews`);
      setReviews(response.data);
    } catch (error) {
      console.error('Error fetching reviews:', error);
    }
  };

  const handleCall = () => {
    if (worker) {
      window.location.href = `tel:${worker.phoneNumber}`;
    }
  };

  const handleWhatsApp = () => {
    if (worker) {
      const message = encodeURIComponent(`Hello, I found you on Omerga Digital. I need your services.`);
      window.open(`https://wa.me/${worker.whatsappNumber}?text=${message}`, '_blank');
    }
  };

  if (loading) {
    return (
      <div className="min-h-screen bg-slate-50 flex items-center justify-center">
        <div className="animate-spin rounded-full h-12 w-12 border-4 border-orange-500 border-t-transparent" />
      </div>
    );
  }

  if (!worker) {
    return (
      <div className="min-h-screen bg-slate-50 flex flex-col items-center justify-center">
        <p className="text-slate-600 text-lg mb-4">Worker not found</p>
        <button
          onClick={() => navigate('/')}
          className="px-6 py-3 bg-orange-500 text-white font-bold rounded-full hover:bg-orange-600"
        >
          Go Home
        </button>
      </div>
    );
  }

  return (
    <div className="min-h-screen bg-slate-50">
      {/* Header */}
      <header className="sticky top-0 z-50 bg-white border-b border-slate-200">
        <div className="p-4">
          <button
            data-testid="back-button-detail"
            onClick={() => navigate(-1)}
            className="p-2 hover:bg-slate-100 rounded-full transition-colors"
          >
            <ArrowLeft className="w-6 h-6 text-slate-700" />
          </button>
        </div>
      </header>

      {/* Profile Section */}
      <div className="bg-white p-6 border-b border-slate-100">
        <div className="flex items-start gap-4">
          <img
            src={worker.profilePhotoUrl}
            alt={worker.fullName}
            className="w-24 h-24 rounded-2xl object-cover shadow-lg"
          />
          <div className="flex-1">
            <div className="flex items-center gap-2 mb-1">
              <h1 className="text-2xl font-bold text-slate-900" style={{ fontFamily: 'Outfit, sans-serif' }}>
                {worker.fullName}
              </h1>
              {worker.verifiedStatus && (
                <BadgeCheck className="w-6 h-6 text-sky-500" data-testid="verified-badge" />
              )}
            </div>
            <div className="flex items-center gap-1 mb-2">
              <Star className="w-5 h-5 text-yellow-500 fill-yellow-500" />
              <span className="text-lg font-semibold text-slate-900">{worker.averageRating.toFixed(1)}</span>
              <span className="text-sm text-slate-600">({worker.totalReviews} reviews)</span>
            </div>
            <div className="flex items-center gap-3 text-sm text-slate-600">
              <div className="flex items-center gap-1">
                <Award className="w-4 h-4" />
                <span>{worker.experienceYears} years exp</span>
              </div>
              <div>•</div>
              <div>{worker.jobsCompleted} jobs</div>
            </div>
          </div>
        </div>

        <div className="mt-4 flex items-start gap-2 text-slate-700">
          <MapPin className="w-5 h-5 text-slate-400 flex-shrink-0 mt-0.5" />
          <div>
            <p className="font-medium">{worker.address}</p>
            <p className="text-sm text-slate-600">{worker.area}, {worker.city}</p>
          </div>
        </div>
      </div>

      {/* Action Buttons */}
      <div className="p-4 bg-white border-b border-slate-100">
        <div className="grid grid-cols-2 gap-3">
          <button
            data-testid="call-button"
            onClick={handleCall}
            className="flex items-center justify-center gap-2 h-12 bg-slate-900 text-white font-bold rounded-full hover:bg-slate-800 transition-colors shadow-lg"
          >
            <Phone className="w-5 h-5" />
            Call Now
          </button>
          <button
            data-testid="whatsapp-button"
            onClick={handleWhatsApp}
            className="flex items-center justify-center gap-2 h-12 bg-[#25D366] text-white font-bold rounded-full hover:bg-[#128C7E] transition-colors shadow-lg shadow-green-500/20"
          >
            <MessageCircle className="w-5 h-5" />
            WhatsApp
          </button>
        </div>
      </div>

      {/* Reviews Section */}
      <div className="p-4">
        <h2 className="text-xl font-semibold text-slate-900 mb-4" style={{ fontFamily: 'Outfit, sans-serif' }}>
          Reviews ({reviews.length})
        </h2>
        {reviews.length === 0 ? (
          <div className="bg-white rounded-xl border border-slate-100 p-6 text-center">
            <p className="text-slate-600">No reviews yet</p>
          </div>
        ) : (
          <div className="flex flex-col gap-3">
            {reviews.map((review) => (
              <div
                key={review.reviewId}
                data-testid={`review-${review.reviewId}`}
                className="bg-white rounded-xl border border-slate-100 p-4 shadow-sm"
              >
                <div className="flex items-center gap-2 mb-2">
                  <div className="flex items-center">
                    {[...Array(5)].map((_, i) => (
                      <Star
                        key={i}
                        className={`w-4 h-4 ${
                          i < review.rating
                            ? 'text-yellow-500 fill-yellow-500'
                            : 'text-slate-300'
                        }`}
                      />
                    ))}
                  </div>
                  <span className="text-sm font-medium text-slate-900">{review.reviewerName}</span>
                </div>
                <p className="text-slate-700">{review.reviewText}</p>
              </div>
            ))}
          </div>
        )}
      </div>
    </div>
  );
};

export default WorkerDetailPage;