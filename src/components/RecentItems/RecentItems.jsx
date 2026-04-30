import styles from './RecentItems.module.css';

function RecentItems({ items }) {
  return (
    <div className={styles.card}>
      <h3 className={styles.heading}>Recent Items</h3>
      <ul className={styles.list}>
        {items.map((item, index) => (
          <li key={index} className={styles.item}>
            <div className={styles.dot} style={{ background: item.color }}></div>
            <div className={styles.details}>
              <p className={styles.name}>{item.name}</p>
              <span className={styles.time}>{item.time}</span>
            </div>
            <span className={styles.status} style={{ color: item.color }}>
              {item.status}
            </span>
          </li>
        ))}
      </ul>
    </div>
  );
}

export default RecentItems;
