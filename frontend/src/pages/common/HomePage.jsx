import { Link } from 'react-router-dom';

const stats = [
  { label: 'Meals Redistributed', value: '1,20,000+' },
  { label: 'Active Donors', value: '850+' },
  { label: 'Registered NGOs', value: '420+' },
];

const HomePage = () => (
  <div className="max-w-5xl mx-auto p-6">
    <h1 className="text-4xl font-bold text-emerald-800 mb-4">Stop Food Waste. Feed Lives.</h1>
    <p className="text-lg mb-6">Annadhan Connect enables structured redistribution of surplus food from events, hotels, and marriages to NGOs and old age homes.</p>
    <div className="flex gap-3 mb-8">
      <Link to="/register" className="bg-emerald-700 text-white px-4 py-2 rounded">Join as Donor/NGO</Link>
      <Link to="/donations" className="border border-emerald-700 px-4 py-2 rounded">View Donations</Link>
    </div>
    <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
      {stats.map((s) => (
        <div key={s.label} className="bg-white rounded shadow p-4">
          <h2 className="text-2xl font-semibold">{s.value}</h2>
          <p className="text-slate-600">{s.label}</p>
        </div>
      ))}
    </div>
  </div>
);

export default HomePage;
