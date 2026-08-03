import MatchScoreCard from "./MatchScoreCard";
import RecommendationCard from "./RecommendationCard";
import SkillsCard from "./SkillsCard";
import StrengthCard from "./StrengthCard";
import SummaryCard from "../../pages/analysis/SummaryCard";

export default function OverallTab({
    evaluation,
}) {

    return (

        <>

            <div className="grid lg:grid-cols-2 gap-6">

                <MatchScoreCard
                    evaluation={evaluation}
                />

                <RecommendationCard
                    evaluation={evaluation}
                />

                <SkillsCard
                    title="Matching Skills"
                    skills={evaluation.matching_skills}
                />

                <SkillsCard
                    title="Missing Skills"
                    skills={evaluation.missing_skills}
                />

                <StrengthCard
                    title="Strengths"
                    items={evaluation.strengths}
                />

                <StrengthCard
                    title="Improvement Areas"
                    items={evaluation.improvement_areas}
                />

            </div>

            <SummaryCard
                summary={evaluation.summary}
            />

        </>

    );

}