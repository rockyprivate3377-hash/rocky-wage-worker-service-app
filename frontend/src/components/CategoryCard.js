import React from 'react';
import * as Icons from 'lucide-react';

const CategoryCard = ({ category, onClick }) => {
  const IconComponent = Icons[category.serviceIcon] || Icons.Circle;

  return (
    <div
      data-testid={`category-card-${category.serviceSlug}`}
      onClick={onClick}
      className="bg-white rounded-xl border border-slate-100 shadow-sm hover:border-orange-200 hover:bg-orange-50/50 transition-all duration-200 cursor-pointer group card"
    >
      <div className="flex flex-col items-center justify-center p-6 gap-3 text-center aspect-square">
        <div className="w-14 h-14 rounded-full bg-orange-100 flex items-center justify-center group-hover:bg-orange-500 transition-colors">
          <IconComponent className="w-7 h-7 text-orange-500 group-hover:text-white transition-colors" strokeWidth={2} />
        </div>
        <h3 className="text-base font-semibold text-slate-900 group-hover:text-orange-600 transition-colors" style={{ fontFamily: 'Outfit, sans-serif' }}>
          {category.serviceName}
        </h3>
      </div>
    </div>
  );
};

export default CategoryCard;