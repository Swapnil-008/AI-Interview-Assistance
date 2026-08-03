import axiosClient from "../axiosClient";

export async function getEvaluation(jobDocumentId) {

    const response = await axiosClient.get(
        `/evaluation/candidates/${jobDocumentId}`
    );

    return response.data;

}