import AdminDashboard from '../admin/AdminDashboard';
import DonorDashboard from '../donor/DonorDashboard';
import NgoDashboard from '../ngo/NgoDashboard';
import { useAuth } from '../../context/AuthContext';

const DashboardRouter = () => {
  const { user } = useAuth();
  if (user?.role === 'DONOR') return <DonorDashboard />;
  if (user?.role === 'NGO') return <NgoDashboard />;
  return <AdminDashboard />;
};

export default DashboardRouter;
