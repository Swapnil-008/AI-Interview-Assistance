import axiosClient from "../axiosClient";

export async function uploadDocument(file, documentType) {

    const formData = new FormData();

    formData.append("file", file);
    formData.append("document_type", documentType);

    const response = await axiosClient.post(
        "/upload",
        formData,
        {
            headers: {
                "Content-Type": "multipart/form-data",
            },
        }
    );

    return response.data;
}