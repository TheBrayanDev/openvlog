import axios from 'axios';

const API_BASE = '/api/records';

const api = axios.create({
  baseURL: API_BASE,
  headers: {
    'Content-Type': 'application/json',
    'X-API-Key': '852a8609f560e694bde03290193f1ff2da2e69d53a0b824e'
  }
});

export const getRecords = async (plate = '') => {
  const url = plate ? `/?plate=${encodeURIComponent(plate)}` : '/';
  const response = await api.get(url);
  return response.data;
};

export const createRecord = async (data) => {
  const response = await api.post('/', data);
  return response.data;
};

export const markPaid = async (id) => {
  const response = await api.patch(`/${id}/pay`);
  return response.data;
};

export const deleteRecord = async (id) => {
  const response = await api.delete(`/${id}`);
  return response.data;
};
