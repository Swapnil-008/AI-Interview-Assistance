export default function UploadProgress() {

    return (

        <div className="w-full mt-6">

            <div className="w-full bg-slate-800 rounded-full h-2">

                <div className="bg-indigo-600 h-2 rounded-full w-full animate-pulse"></div>

            </div>

            <p className="text-slate-400 text-sm mt-3">

                Uploading document...

            </p>

        </div>

    );

}