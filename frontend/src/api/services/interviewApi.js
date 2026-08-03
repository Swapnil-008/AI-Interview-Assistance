import axiosClient from "../axiosClient";

export async function getInterviewQuestions(jobDocumentId) {

    const response = await axiosClient.get(
        `/interview/questions/${jobDocumentId}`
    );

    return response.data;

}