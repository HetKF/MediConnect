import { Region, Hospital } from '../types';

const BASE_URL = import.meta.env.VITE_API_BASE_URL || 'http://localhost:8000';

async function get<T>(path: string): Promise<T> {
  const res = await fetch(`${BASE_URL}${path}`);
  if (!res.ok) {
    throw new Error(`API error ${res.status} on ${path}`);
  }
  return res.json();
}

export const api = {
  getRegions: () => get<Region[]>('/regions/'),
  getHospitals: (regionId?: string) =>
    get<Hospital[]>(regionId ? `/hospitals/?region_id=${regionId}` : '/hospitals/'),
};
