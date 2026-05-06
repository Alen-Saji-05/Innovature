import './App.css';
import StatsCard from './components/StatsCard/StatsCard';
import RecentItems from './components/RecentItems/RecentItems';
import Announcements from './components/Announcements/Announcements';
import QuickActions from './components/QuickActions/QuickActions';

// Sample data passed as props
const statsData = [
  { title: 'Total Users', value: '2,450', icon: '👥', trend: 12 },
  { title: 'Revenue', value: '$18.2k', icon: '💰', trend: 8 },
  { title: 'Orders', value: '364', icon: '📦', trend: -3 },
  { title: 'Visitors', value: '12.5k', icon: '👁️', trend: 5 },
];

const recentItemsData = [
  { name: 'New user registered', time: '2 min ago', status: 'Active', color: '#34d399' },
  { name: 'Order #1234 placed', time: '15 min ago', status: 'Pending', color: '#fbbf24' },
  { name: 'Payment received', time: '1 hr ago', status: 'Completed', color: '#8b5cf6' },
  { name: 'Server backup done', time: '3 hrs ago', status: 'Done', color: '#34d399' },
  { name: 'New comment posted', time: '5 hrs ago', status: 'Review', color: '#f87171' },
];

const announcementsData = [
  {
    badge: '🚀',
    title: 'Version 2.0 Released',
    description: 'New dashboard features and performance improvements are live.',
    date: 'April 28, 2026',
    badgeColor: '#8b5cf6',
  },
  {
    badge: '🔧',
    title: 'Scheduled Maintenance',
    description: 'System will be down for maintenance on May 2nd from 2-4 AM.',
    date: 'April 26, 2026',
    badgeColor: '#fbbf24',
  },
  {
    badge: '📢',
    title: 'Team Meeting',
    description: 'Monthly all-hands meeting this Friday at 3 PM.',
    date: 'April 25, 2026',
    badgeColor: '#34d399',
  },
];

const quickActionsData = [
  { icon: '➕', label: 'New Order', color: '#8b5cf6' },
  { icon: '📊', label: 'Reports', color: '#3b82f6' },
  { icon: '👤', label: 'Add User', color: '#34d399' },
  { icon: '⚙️', label: 'Settings', color: '#f59e0b' },
];

function App() {
  return (
    <div className="dashboard">
      <header className="header">
        <h1>Dashboard</h1>
        <p>Welcome back! Here is your overview.</p>
      </header>

      {/* Stats Cards */}
      <section className="statsGrid">
        {statsData.map((stat, index) => (
          <StatsCard
            key={index}
            title={stat.title}
            value={stat.value}
            icon={stat.icon}
            trend={stat.trend}
          />
        ))}
      </section>

      {/* Bottom Section: Recent Items + Announcements */}
      <section className="bottomGrid">
        <RecentItems items={recentItemsData} />
        <Announcements items={announcementsData} />
      </section>

      {/* Quick Actions */}
      <QuickActions actions={quickActionsData} />
    </div>
  );
}

export default App;
