import axios from "axios";

const apiAuthBaseUrl = `${window.location.protocol}//${window.location.hostname}:8000/api/v1/auth`;

const axiosAuthClient = axios.create({
    baseURL: apiAuthBaseUrl,
    withCredentials: true,
    headers: {
        "Content-Type": "application/json",
    },
});

export default axiosAuthClient;