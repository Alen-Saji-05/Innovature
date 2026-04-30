import styles from './StatsCard.module.css';

function StatsCard({ title, value, icon, trend }) {
  return (
    <div className={styles.card}>
      <div className={styles.icon}>{icon}</div>
      <div className={styles.info}>
        <p className={styles.title}>{title}</p>
        <h2 className={styles.value}>{value}</h2>
        {trend && (
          <span className={`${styles.trend} ${trend > 0 ? styles.up : styles.down}`}>
            {trend > 0 ? '↑' : '↓'} {Math.abs(trend)}%
          </span>
        )}
      </div>
    </div>
  );
}

export default StatsCard;
