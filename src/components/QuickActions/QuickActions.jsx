import styles from './QuickActions.module.css';

function QuickActions({ actions }) {
  return (
    <div className={styles.card}>
      <h3 className={styles.heading}>Quick Actions</h3>
      <div className={styles.grid}>
        {actions.map((action, index) => (
          <button
            key={index}
            className={styles.btn}
            style={{ background: action.color }}
          >
            <span className={styles.icon}>{action.icon}</span>
            <span className={styles.label}>{action.label}</span>
          </button>
        ))}
      </div>
    </div>
  );
}

export default QuickActions;
