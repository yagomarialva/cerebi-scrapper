import React from 'react';
import { getStatColor } from '../../utils/helpers';

interface StatBarProps {
  statName: string;
  statValue: number;
  maxValue?: number;
  showValue?: boolean;
  className?: string;
}

const StatBar: React.FC<StatBarProps> = ({
  statName,
  statValue,
  maxValue = 200,
  showValue = true,
  className = '',
}) => {
  const percentage = Math.min((statValue / maxValue) * 100, 100);
  const color = getStatColor(statValue, statName);

  return (
    <div className={`flex items-center space-x-3 ${className}`}>
      <div className="w-24 text-sm font-medium text-gray-700 capitalize">
        {statName.replace('_', ' ')}
      </div>
      
      {showValue && (
        <div className="w-12 text-sm font-semibold text-gray-900 text-right">
          {statValue}
        </div>
      )}
      
      <div className="flex-1 stat-bar">
        <div
          className="stat-fill"
          style={{
            width: `${percentage}%`,
            backgroundColor: color,
          }}
        />
      </div>
      
      {!showValue && (
        <div className="w-12 text-xs text-gray-500 text-right">
          {percentage.toFixed(0)}%
        </div>
      )}
    </div>
  );
};

export default StatBar;