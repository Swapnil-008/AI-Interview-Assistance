import axiosAuthClient from "../axiosAuthClient";

export const sendOtp = (name, email) =>
    axiosAuthClient.post("/send-otp", {
        name,
        email,
    });

export const verifyOtp = (email, otp) =>
    axiosAuthClient.post("/verify-otp", {
        email,
        otp,
    });

export const registerUser = (user) =>
    axiosAuthClient.post("/register", user);

export const loginUser = (email, password) =>
    axiosAuthClient.post("/login", {
        email,
        password,
    });

export const logoutUser = () =>
    axiosAuthClient.post("/logout");

export const getCurrentUser = () =>
    axiosAuthClient.get("/me");