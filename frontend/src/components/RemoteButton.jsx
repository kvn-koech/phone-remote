import React from 'react';

const RemoteButton = ({ onClick, children, className = '', shape = 'round' }) => {
  const shapeClass = shape === 'round' ? 'btn-round' : 'btn-pill';
  
  // Vibrate on press if supported
  const handlePress = () => {
    if (navigator.vibrate) {
      navigator.vibrate(50);
    }
    if (onClick) {
      onClick();
    }
  };

  return (
    <button 
      className={`remote-btn ${shapeClass} ${className}`}
      onClick={handlePress}
    >
      {children}
    </button>
  );
};

export default RemoteButton;
