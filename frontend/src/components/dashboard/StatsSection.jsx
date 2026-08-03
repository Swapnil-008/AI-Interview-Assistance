import StatsCard from "../cards/StatsCard";

export default function StatsSection() {

    return (

        <div className="grid grid-cols-1 md:grid-cols-2 xl:grid-cols-4 gap-6">

            <StatsCard
                title="Resume Score"
                value="84%"
                subtitle="Latest ATS Score"
            />

            <StatsCard
                title="Match Score"
                value="82%"
                subtitle="Latest Job Match"
            />

            <StatsCard
                title="Jobs Analysed"
                value="8"
                subtitle="Total AI Evaluations"
            />

            <StatsCard
                title="Interview Sets"
                value="8"
                subtitle="Generated Questions"
            />

        </div>

    );

}