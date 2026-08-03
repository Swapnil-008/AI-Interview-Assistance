export default function StrengthCard({
    title,
    items,
}) {

    return (

        <div className="bg-slate-900/60 border border-slate-800 rounded-2xl p-8">

            <h2 className="text-xl font-semibold text-white">

                {title}

            </h2>

            <ul className="mt-5 space-y-3">

                {items.map((item) => (

                    <li
                        key={item}
                        className="text-slate-300"
                    >

                        • {item}

                    </li>

                ))}

            </ul>

        </div>

    );

}