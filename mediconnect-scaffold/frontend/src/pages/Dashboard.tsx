import { useEffect, useState } from 'react';
import { api } from '../api/client';
import { Region, Hospital } from '../types';

function utilizationPct(occupied: number, total: number): number {
  if (total === 0) return 0;
  return Math.round((occupied / total) * 100);
}

function riskColor(pct: number): string {
  if (pct >= 90) return 'bg-red-100 text-red-800 border-red-300';
  if (pct >= 75) return 'bg-amber-100 text-amber-800 border-amber-300';
  return 'bg-emerald-100 text-emerald-800 border-emerald-300';
}

export default function Dashboard() {
  const [regions, setRegions] = useState<Region[]>([]);
  const [hospitals, setHospitals] = useState<Hospital[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    Promise.all([api.getRegions(), api.getHospitals()])
      .then(([r, h]) => {
        setRegions(r);
        setHospitals(h);
      })
      .catch((e) => setError(e.message))
      .finally(() => setLoading(false));
  }, []);

  if (loading) return <div className="p-8 text-slate-500">Loading capacity data...</div>;
  if (error)
    return (
      <div className="p-8 text-red-600">
        Couldn't reach the backend ({error}). Is the API running on the URL in VITE_API_BASE_URL?
      </div>
    );

  return (
    <div className="min-h-screen bg-slate-50 p-6 sm:p-10">
      <header className="mb-8">
        <h1 className="text-2xl font-bold text-slate-900">MediConnect — Command Center</h1>
        <p className="text-sm text-slate-500 mt-1">
          Current bed/ICU snapshot across regions. Prototype — synthetic data, no forecasting yet.
        </p>
      </header>

      <div className="space-y-10">
        {regions.map((region) => {
          const regionHospitals = hospitals.filter((h) => h.region_id === region.id);
          return (
            <section key={region.id}>
              <h2 className="text-lg font-semibold text-slate-800 mb-3">
                {region.name}, {region.state}
                <span className="ml-2 text-sm font-normal text-slate-400">
                  pop. {region.population.toLocaleString()}
                </span>
              </h2>

              <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-4">
                {regionHospitals.map((h) => {
                  const bedPct = utilizationPct(h.occupied_beds, h.total_beds);
                  const icuPct = utilizationPct(h.icu_occupied, h.icu_beds);
                  return (
                    <div
                      key={h.id}
                      className="rounded-xl border border-slate-200 bg-white p-4 shadow-sm"
                    >
                      <div className="font-medium text-slate-900 mb-2">{h.name}</div>

                      <div className="space-y-1.5 text-sm">
                        <div className={`flex justify-between px-2 py-1 rounded border ${riskColor(bedPct)}`}>
                          <span>General beds</span>
                          <span>{h.occupied_beds}/{h.total_beds} ({bedPct}%)</span>
                        </div>
                        <div className={`flex justify-between px-2 py-1 rounded border ${riskColor(icuPct)}`}>
                          <span>ICU beds</span>
                          <span>{h.icu_occupied}/{h.icu_beds} ({icuPct}%)</span>
                        </div>
                        <div className="flex justify-between px-2 py-1 text-slate-600">
                          <span>Ventilators free</span>
                          <span>{h.ventilators_available}/{h.ventilators_total}</span>
                        </div>
                        <div className="flex justify-between px-2 py-1 text-slate-600">
                          <span>Oxygen level</span>
                          <span>{h.oxygen_level_pct}%</span>
                        </div>
                        <div className="flex justify-between px-2 py-1 text-slate-600">
                          <span>Ambulances available</span>
                          <span>{h.ambulances_available}</span>
                        </div>
                      </div>
                    </div>
                  );
                })}
              </div>
            </section>
          );
        })}
      </div>
    </div>
  );
}
