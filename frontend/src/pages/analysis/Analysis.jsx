import { useEffect, useState } from "react";
import { useParams } from "react-router-dom";

import DashboardLayout from "../../components/layout/DashboardLayout";
import AnalysisHeader from "../../components/analysis/AnalysisHeader";
import MatchScoreCard from "../../components/analysis/MatchScoreCard";
import RecommendationCard from "../../components/analysis/RecommendationCard";
import SkillsCard from "../../components/analysis/SkillsCard";
import StrengthCard from "../../components/analysis/StrengthCard";
import SummaryCard from "./SummaryCard";
import { getEvaluation } from "../../api/services/evaluationApi";
import AnalysisTabs from "../../components/analysis/AnalysisTabs";
import OverallTab from "../../components/analysis/OverallTab";
import ResumeSuggestionsTab from "../../components/analysis/ResumeSuggestionsTab";
import InterviewQuestionsTab from "../../components/analysis/InterviewQuestionsTab";
import SkillGapTab from "../../components/analysis/SkillGapTab";
import LearningRoadmapTab from "../../components/analysis/LearningRoadmapTab";

export default function Analysis() {

    const { jobDocumentId } = useParams();

    const [evaluation, setEvaluation] = useState(null);
    const [activeTab, setActiveTab] = useState("Overall");
    const [loading, setLoading] = useState(true);
    const [error, setError] = useState("");

    useEffect(() => {

        loadEvaluation();

    }, [jobDocumentId]);

    async function loadEvaluation() {

        try {

            setLoading(true);
            setError("");

            const response = await getEvaluation(jobDocumentId);

            if (
                response.results &&
                response.results.length > 0
            ) {

                setEvaluation(response.results[0].evaluation);

            } else {

                setError("No evaluation found.");

            }

        } catch (err) {

            setError(
                err.response?.data?.detail ||
                "Something went wrong."
            );

        } finally {

            setLoading(false);

        }

    }

    if (loading) {

        return (

            <DashboardLayout>

                <div className="flex justify-center items-center h-[70vh]">

                    <div className="text-center">

                        <div className="w-14 h-14 border-4 border-indigo-600 border-t-transparent rounded-full animate-spin mx-auto"></div>

                        <p className="text-slate-400 mt-6">

                            AI is analyzing the candidate...

                        </p>

                    </div>

                </div>

            </DashboardLayout>

        );

    }

    if (error) {

        return (

            <DashboardLayout>

                <div className="bg-red-500/10 border border-red-500 rounded-2xl p-8">

                    <h2 className="text-red-400 text-xl font-semibold">

                        {error}

                    </h2>

                </div>

            </DashboardLayout>

        );

    }

    return (

        <DashboardLayout>

            <AnalysisHeader />

            <AnalysisTabs
                activeTab={activeTab}
                setActiveTab={setActiveTab}
            />

            {activeTab === "Overall" && (

                <OverallTab
                    evaluation={evaluation}
                />

            )}

            {activeTab === "Resume Suggestions" && (

                <ResumeSuggestionsTab
                    jobDocumentId={jobDocumentId}
                />

            )}

            {activeTab === "Interview Questions" && (

                <InterviewQuestionsTab
                    jobDocumentId={jobDocumentId}
                />

            )}

            {activeTab === "Skill Gap" && (

                <SkillGapTab
                    jobDocumentId={jobDocumentId}
                />

            )}

            {activeTab === "Learning Roadmap" && (

                <LearningRoadmapTab
                    jobDocumentId={jobDocumentId}
                />

            )}

            <SummaryCard
                summary={evaluation.summary}
            />

        </DashboardLayout>

    );

}