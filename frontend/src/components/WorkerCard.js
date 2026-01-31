import React from 'react';
import { Star, MapPin, BadgeCheck, Phone, MessageCircle } from 'lucide-react';

const WorkerCard = ({ worker, onClick }) => {
  const handleCall = (e) => {
    e.stopPropagation();
    window.location.href = `tel:${worker.phoneNumber}`;
  };

  const handleWhatsApp = (e) => {
    e.stopPropagation();
    const message = encodeURIComponent(`Hello, I found you on Omerga Digital. I need your services.`);
    window.open(`https://wa.me/${worker.whatsappNumber}?text=${message}`, '_blank');
  };

  return (
    <div
      data-testid={`worker-card-${worker.workerId}`}
      onClick={onClick}
      className="bg-white rounded-xl border border-slate-100 shadow-sm hover:shadow-md transition-all duration-200 cursor-pointer card"
    >
      <div className="flex items-center p-4 gap-4">
        {/* Profile Photo */}
        <img
          src={worker.profilePhotoUrl}
          alt={worker.fullName}
          className="w-20 h-20 rounded-xl object-cover flex-shrink-0 shadow-md"
        />

        {/* Worker Info */}
        <div className="flex-1 min-w-0">
          <div className="flex items-center gap-2 mb-1">
            <h3 className="text-lg font-bold text-slate-900 truncate" style={{ fontFamily: 'Outfit, sans-serif' }}>
              {worker.fullName}
            </h3>
            {worker.verifiedStatus && (
              <BadgeCheck className="w-5 h-5 text-sky-500 flex-shrink-0" />
            )}
          </div>

          <div className="flex items-center gap-1 mb-2">
            <Star className="w-4 h-4 text-yellow-500 fill-yellow-500" />
            <span className="text-sm font-semibold text-slate-900">{worker.averageRating.toFixed(1)}</span>
            <span className="text-xs text-slate-600">({worker.totalReviews})</span>
            <span className="text-xs text-slate-400 mx-1">•</span>
            <span className="text-xs text-slate-600">{worker.jobsCompleted} jobs</span>
          </div>

          <div className="flex items-center gap-1 text-xs text-slate-600 mb-3">
            <MapPin className="w-3.5 h-3.5 text-slate-400" />
            <span className="truncate">{worker.area}</span>
          </div>

          {/* Action Buttons */}
          <div className="flex gap-2">
            <button
              data-testid={`call-button-${worker.workerId}`}
              onClick={handleCall}
              className="flex-1 h-9 bg-slate-900 text-white text-sm font-bold rounded-full hover:bg-slate-800 transition-colors flex items-center justify-center gap-1.5"
            >
              <Phone className="w-4 h-4" />
              Call
            </button>
            <button
              data-testid={`whatsapp-button-${worker.workerId}`}
              onClick={handleWhatsApp}
              className="flex-1 h-9 bg-[#25D366] text-white text-sm font-bold rounded-full hover:bg-[#128C7E] transition-colors flex items-center justify-center gap-1.5 shadow-md shadow-green-500/20"
            >
              <MessageCircle className="w-4 h-4" />
              Chat
            </button>
          </div>
        </div>
      </div>
    </div>
  );
};

export default WorkerCard;