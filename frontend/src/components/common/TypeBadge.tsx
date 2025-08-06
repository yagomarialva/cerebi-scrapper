import React from 'react';
import { getTypeColor } from '../../utils/helpers';

interface TypeBadgeProps {
  type: string;
  className?: string;
}

const TypeBadge: React.FC<TypeBadgeProps> = ({ type, className = '' }) => {
  const backgroundColor = getTypeColor(type);

  return (
    <span
      className={`type-badge ${className}`}
      style={{ backgroundColor }}
    >
      {type}
    </span>
  );
};

export default TypeBadge;