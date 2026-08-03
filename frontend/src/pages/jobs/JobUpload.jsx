import { useNavigate } from "react-router-dom";
import DashboardLayout from "../../components/layout/DashboardLayout";
import DocumentUploadCard from "../../components/upload/DocumentUploadCard";

export default function JobUpload() {

    const navigate = useNavigate();

    function handleSuccess() {

        navigate("/matching/candidates");

    }

    return (

        <DashboardLayout>

            <DocumentUploadCard
                title="Upload Job Description"
                description="Upload Job Description."
                documentType="JOB_DESCRIPTION"
                onUploadSuccess={handleSuccess}
            />

        </DashboardLayout>

    );

}