import axiosClient from "../axiosClient";

export async function getLearningRoadmap(jobDocumentId) {

    const response = await axiosClient.get(
        `/learning-roadmap/${jobDocumentId}`
    );

    return response.data;

}