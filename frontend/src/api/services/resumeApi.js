import axiosClient from "../axiosClient";

export async function uploadResume(formData) {
    const response = await axiosClient.post(
        "/resume/upload",
        formData,
        {
            headers: {
                "Content-Type": "multipart/form-data",
            },
        }
    );

    return response.data;
}

export async function getResumeSuggestions(jobDocumentId) {
    const response = await axiosClient.get(
        `/resume/suggestions/${jobDocumentId}`
    );

    return response.data;
}