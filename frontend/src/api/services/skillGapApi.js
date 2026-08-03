import axiosClient from "../axiosClient";

export async function getSkillGap(jobDocumentId) {

    const response = await axiosClient.get(
        `/skill-gap/${jobDocumentId}`
    );

    return response.data;

}