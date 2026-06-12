import axios from 'axios';

const API_URL = `http://${window.location.hostname}:5000/api`;

export const sendCommand = async (command) => {
  try {
    const response = await axios.post(`${API_URL}/command`, { command });
    return response.data;
  } catch (error) {
    console.error(`Error sending command ${command}:`, error);
    throw error;
  }
};

export const checkStatus = async () => {
  try {
    const response = await axios.get(`${API_URL}/status`);
    return response.data;
  } catch (error) {
    console.error("Error checking TV status:", error);
    throw error;
  }
};
