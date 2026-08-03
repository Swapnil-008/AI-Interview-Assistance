export default function FeatureCard({
    title,
    description,
    emoji
}) {
    return (

        <div className="bg-white/10 backdrop-blur-xl border border-white/10 rounded-3xl p-8 hover:-translate-y-2 transition duration-300 shadow-xl">

            <div className="text-5xl mb-5">
                {emoji}
            </div>

            <h2 className="text-2xl font-bold text-white mb-4">
                {title}
            </h2>

            <p className="text-slate-300 leading-7">
                {description}
            </p>

        </div>

    );
}