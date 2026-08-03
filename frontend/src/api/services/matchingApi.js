import axiosClient from "../axiosClient";

export async function getMatchingJobs() {

    const response = await axiosClient.get(
        "/matching/jobs"
    );

    return response.data;

}

export async function getMatchingCandidates() {

    const response = await axiosClient.get(
        "/matching/candidates"
    );

    return response.data;

}