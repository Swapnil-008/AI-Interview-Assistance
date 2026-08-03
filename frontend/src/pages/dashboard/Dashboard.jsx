import DashboardLayout from "../../components/layout/DashboardLayout";

import HeroSection from "../../components/dashboard/HeroSection";
import StatsSection from "../../components/dashboard/StatsSection";
import QuickActions from "../../components/dashboard/QuickActions";
import RecentAnalysis from "../../components/dashboard/RecentAnalysis";

export default function Dashboard() {
    return (
        <DashboardLayout>

            <HeroSection />

            <StatsSection />

            <QuickActions />

            <RecentAnalysis />

        </DashboardLayout>
    );
}