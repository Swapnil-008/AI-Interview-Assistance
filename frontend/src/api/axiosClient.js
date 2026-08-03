import axios from "axios";

const apiBaseUrl = `${window.location.protocol}//${window.location.hostname}:8000/api/v1`;

const axiosClient = axios.create({
    baseURL: apiBaseUrl,
    withCredentials: true,
    headers: {
        "Content-Type": "application/json",
    },
});

export default axiosClient;