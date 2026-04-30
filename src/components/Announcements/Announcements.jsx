import styles from './Announcements.module.css';

function Announcements({ items }) {
  return (
    <div className={styles.card}>
      <h3 className={styles.heading}>Announcements</h3>
      <div className={styles.list}>
        {items.map((item, index) => (
          <div key={index} className={styles.item}>
            <div
              className={styles.badge}
              style={{ background: item.badgeColor || '#8b5cf6' }}
            >
              {item.badge}
            </div>
            <div className={styles.content}>
              <p className={styles.title}>{item.title}</p>
              <p className={styles.desc}>{item.description}</p>
              <span className={styles.date}>{item.date}</span>
            </div>
          </div>
        ))}
      </div>
    </div>
  );
}

export default Announcements;
