import { useNavigate } from "react-router-dom";
import DashboardLayout from "../../components/layout/DashboardLayout";
import DocumentUploadCard from "../../components/upload/DocumentUploadCard";

export default function Resume() {

    const navigate = useNavigate();

    function handleSuccess() {

        navigate("/matching/jobs");

    }

    return (

        <DashboardLayout>

            <DocumentUploadCard
                title="Upload Resume"
                description="Upload your latest resume."
                documentType="RESUME"
                onUploadSuccess={handleSuccess}
            />

        </DashboardLayout>

    );

}