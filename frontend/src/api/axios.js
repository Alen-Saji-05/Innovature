import axios from "axios";

// Axios instance with base URL pointing to Flask backend
const API = axios.create({
  baseURL: "http://localhost:5000/api",
  timeout: 5000,
  headers: {
    "Content-Type": "application/json",
  },
});

export default API;
