export interface Region {
  id: string;
  name: string;
  state: string;
  population: number;
}

export interface Hospital {
  id: string;
  name: string;
  region_id: string;
  total_beds: number;
  occupied_beds: number;
  icu_beds: number;
  icu_occupied: number;
  ventilators_available: number;
  ventilators_total: number;
  oxygen_level_pct: number;
  staff_available_pct: number;
  ambulances_available: number;
}
