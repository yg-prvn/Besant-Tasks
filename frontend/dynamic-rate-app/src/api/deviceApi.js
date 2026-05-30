import axios from "axios";

const BASE_URL = "http://127.0.0.1:8000/api";

export const getDevices = () =>
  axios.get(`${BASE_URL}/devices/list/`);

export const getAlerts = () =>
  axios.get(`${BASE_URL}/alerts/`);