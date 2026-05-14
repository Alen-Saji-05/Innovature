import { useState, useEffect } from 'react';
import './App.css';

// Step labels for the progress bar
const STEPS = ['Account', 'Personal', 'Preferences'];

// Load saved form data from localStorage (or use defaults)
function loadSaved() {
  try {
    const saved = localStorage.getItem('registrationForm');
    if (saved) return JSON.parse(saved);
  } catch (e) {
    /* ignore parse errors */
  }
  return {
    email: '',
    password: '',
    confirmPassword: '',
    firstName: '',
    lastName: '',
    phone: '',
    role: '',
    newsletter: false,
  };
}

// Simple password strength checker
function getPasswordStrength(pw) {
  if (!pw) return { level: 0, label: '' };
  let score = 0;
  if (pw.length >= 8) score++;
  if (/[A-Z]/.test(pw)) score++;
  if (/[0-9]/.test(pw)) score++;
  if (/[^A-Za-z0-9]/.test(pw)) score++;
  if (score <= 1) return { level: 1, label: 'Weak' };
  if (score <= 2) return { level: 2, label: 'Medium' };
  return { level: 3, label: 'Strong' };
}

export default function App() {
  const [step, setStep] = useState(0);
  const [formData, setFormData] = useState(loadSaved);
  const [errors, setErrors] = useState({});
  const [submitted, setSubmitted] = useState(false);

  // Save to localStorage whenever formData changes
  useEffect(() => {
    localStorage.setItem('registrationForm', JSON.stringify(formData));
  }, [formData]);

  // Generic change handler for controlled inputs
  function handleChange(e) {
    const { name, value, type, checked } = e.target;
    setFormData((prev) => ({
      ...prev,
      [name]: type === 'checkbox' ? checked : value,
    }));
    // Clear error for this field on change
    setErrors((prev) => ({ ...prev, [name]: '' }));
  }

  // Validation per step
  function validate() {
    const errs = {};

    if (step === 0) {
      if (!formData.email.trim()) {
        errs.email = 'Email is required';
      } else if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(formData.email)) {
        errs.email = 'Enter a valid email';
      }
      if (!formData.password) {
        errs.password = 'Password is required';
      } else if (formData.password.length < 8) {
        errs.password = 'Must be at least 8 characters';
      }
      if (formData.password !== formData.confirmPassword) {
        errs.confirmPassword = 'Passwords do not match';
      }
    }

    if (step === 1) {
      if (!formData.firstName.trim()) errs.firstName = 'First name is required';
      if (!formData.lastName.trim()) errs.lastName = 'Last name is required';
      if (formData.phone && !/^\d{10,15}$/.test(formData.phone)) {
        errs.phone = 'Enter a valid phone number';
      }
    }

    if (step === 2) {
      if (!formData.role) errs.role = 'Please select a role';
    }

    setErrors(errs);
    return Object.keys(errs).length === 0;
  }

  function next() {
    if (validate()) setStep((s) => s + 1);
  }

  function back() {
    setStep((s) => s - 1);
  }

  function handleSubmit(e) {
    e.preventDefault();
    if (validate()) {
      setSubmitted(true);
      // Optionally clear localStorage after submission
      // localStorage.removeItem('registrationForm');
    }
  }

  function reset() {
    setFormData({
      email: '',
      password: '',
      confirmPassword: '',
      firstName: '',
      lastName: '',
      phone: '',
      role: '',
      newsletter: false,
    });
    setErrors({});
    setStep(0);
    setSubmitted(false);
    localStorage.removeItem('registrationForm');
  }

  const strength = getPasswordStrength(formData.password);

  // ---- Render ----
  return (
    <div className="card">
      {!submitted ? (
        <>
          <h1>Create Account</h1>
          <p className="subtitle">Step {step + 1} of {STEPS.length} — {STEPS[step]}</p>

          {/* Step Labels */}
          <div className="step-labels">
            {STEPS.map((label, i) => (
              <span
                key={label}
                className={i < step ? 'done' : i === step ? 'active' : ''}
              >
                {label}
              </span>
            ))}
          </div>

          {/* Progress Bar */}
          <div className="progress-bar" role="progressbar" aria-valuenow={step + 1} aria-valuemin={1} aria-valuemax={STEPS.length}>
            {STEPS.map((label, i) => (
              <div
                key={label}
                className={`step-dot ${i < step ? 'done' : i === step ? 'active' : ''}`}
              />
            ))}
          </div>

          <form onSubmit={handleSubmit}>
            {/* Step 1: Account */}
            {step === 0 && (
              <>
                <div className="form-group">
                  <label htmlFor="email">Email</label>
                  <input
                    id="email"
                    name="email"
                    type="email"
                    placeholder="you@example.com"
                    value={formData.email}
                    onChange={handleChange}
                    className={errors.email ? 'error' : ''}
                  />
                  {errors.email && <div className="error-text">{errors.email}</div>}
                </div>

                <div className="form-group">
                  <label htmlFor="password">Password</label>
                  <input
                    id="password"
                    name="password"
                    type="password"
                    placeholder="Min 8 characters"
                    value={formData.password}
                    onChange={handleChange}
                    className={errors.password ? 'error' : ''}
                  />
                  {errors.password && <div className="error-text">{errors.password}</div>}
                  {formData.password && (
                    <>
                      <div className="strength-bar">
                        {[1, 2, 3].map((seg) => (
                          <div
                            key={seg}
                            className={`segment ${
                              seg <= strength.level
                                ? strength.level === 1 ? 'weak' : strength.level === 2 ? 'medium' : 'strong'
                                : ''
                            }`}
                          />
                        ))}
                      </div>
                      <div className="strength-text">{strength.label}</div>
                    </>
                  )}
                </div>

                <div className="form-group">
                  <label htmlFor="confirmPassword">Confirm Password</label>
                  <input
                    id="confirmPassword"
                    name="confirmPassword"
                    type="password"
                    placeholder="Re-enter password"
                    value={formData.confirmPassword}
                    onChange={handleChange}
                    className={errors.confirmPassword ? 'error' : ''}
                  />
                  {errors.confirmPassword && <div className="error-text">{errors.confirmPassword}</div>}
                </div>
              </>
            )}

            {/* Step 2: Personal Info */}
            {step === 1 && (
              <>
                <div className="form-group">
                  <label htmlFor="firstName">First Name</label>
                  <input
                    id="firstName"
                    name="firstName"
                    type="text"
                    placeholder="John"
                    value={formData.firstName}
                    onChange={handleChange}
                    className={errors.firstName ? 'error' : ''}
                  />
                  {errors.firstName && <div className="error-text">{errors.firstName}</div>}
                </div>

                <div className="form-group">
                  <label htmlFor="lastName">Last Name</label>
                  <input
                    id="lastName"
                    name="lastName"
                    type="text"
                    placeholder="Doe"
                    value={formData.lastName}
                    onChange={handleChange}
                    className={errors.lastName ? 'error' : ''}
                  />
                  {errors.lastName && <div className="error-text">{errors.lastName}</div>}
                </div>

                <div className="form-group">
                  <label htmlFor="phone">Phone (optional)</label>
                  <input
                    id="phone"
                    name="phone"
                    type="tel"
                    placeholder="1234567890"
                    value={formData.phone}
                    onChange={handleChange}
                    className={errors.phone ? 'error' : ''}
                  />
                  {errors.phone && <div className="error-text">{errors.phone}</div>}
                </div>
              </>
            )}

            {/* Step 3: Preferences */}
            {step === 2 && (
              <>
                <div className="form-group">
                  <label htmlFor="role">Role</label>
                  <select
                    id="role"
                    name="role"
                    value={formData.role}
                    onChange={handleChange}
                    className={errors.role ? 'error' : ''}
                  >
                    <option value="">Select a role</option>
                    <option value="student">Student</option>
                    <option value="developer">Developer</option>
                    <option value="designer">Designer</option>
                    <option value="other">Other</option>
                  </select>
                  {errors.role && <div className="error-text">{errors.role}</div>}
                </div>

                <div className="form-group" style={{ display: 'flex', alignItems: 'center', gap: '0.5rem' }}>
                  <input
                    id="newsletter"
                    name="newsletter"
                    type="checkbox"
                    checked={formData.newsletter}
                    onChange={handleChange}
                    style={{ width: 'auto' }}
                  />
                  <label htmlFor="newsletter" style={{ margin: 0, cursor: 'pointer' }}>
                    Subscribe to newsletter
                  </label>
                </div>
              </>
            )}

            {/* Buttons */}
            <div className="btn-row">
              {step > 0 && (
                <button type="button" className="btn btn-secondary" onClick={back}>
                  Back
                </button>
              )}
              {step < STEPS.length - 1 ? (
                <button type="button" className="btn btn-primary" onClick={next}>
                  Next
                </button>
              ) : (
                <button type="submit" className="btn btn-primary">
                  Submit
                </button>
              )}
            </div>
          </form>
        </>
      ) : (
        /* Success Screen */
        <div className="success">
          <div className="checkmark">✓</div>
          <h2>Registration Complete!</h2>
          <p>Your account has been created successfully.</p>

          <div className="summary">
            <div className="row"><span>Email</span><span>{formData.email}</span></div>
            <div className="row"><span>Name</span><span>{formData.firstName} {formData.lastName}</span></div>
            {formData.phone && <div className="row"><span>Phone</span><span>{formData.phone}</span></div>}
            <div className="row"><span>Role</span><span>{formData.role}</span></div>
            <div className="row"><span>Newsletter</span><span>{formData.newsletter ? 'Yes' : 'No'}</span></div>
          </div>

          <button className="btn btn-primary" onClick={reset} style={{ width: '100%' }}>
            Start Over
          </button>
        </div>
      )}
    </div>
  );
}
