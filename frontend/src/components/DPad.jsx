import React from 'react';

const DPad = ({ onCommand }) => {
  const handlePress = (cmd) => {
    if (navigator.vibrate) {
      navigator.vibrate(50);
    }
    onCommand(cmd);
  };

  return (
    <div className="dpad-container">
      <button className="dpad-btn dpad-up" onClick={() => handlePress('UP')}>
        <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round"><polyline points="18 15 12 9 6 15"></polyline></svg>
      </button>
      <button className="dpad-btn dpad-down" onClick={() => handlePress('DOWN')}>
        <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round"><polyline points="6 9 12 15 18 9"></polyline></svg>
      </button>
      <button className="dpad-btn dpad-left" onClick={() => handlePress('LEFT')}>
        <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round"><polyline points="15 18 9 12 15 6"></polyline></svg>
      </button>
      <button className="dpad-btn dpad-right" onClick={() => handlePress('RIGHT')}>
        <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round"><polyline points="9 18 15 12 9 6"></polyline></svg>
      </button>
      <button className="dpad-ok" onClick={() => handlePress('OK')}>
        OK
      </button>
    </div>
  );
};

export default DPad;
