import Link from 'next/link'

export default function Home() {
  return (
    <div className="flex flex-col items-center justify-center h-screen text-center">
      <h1 className="text-4xl font-bold">AgentCourt ⚖️</h1>
      <p className="mt-4 text-lg">Autonomous Legal Redressal Agent</p>
      <div className="mt-6">
        <Link href="/upload">
          <button className="px-6 py-3 bg-blue-600 text-white rounded-lg">Upload Contract</button>
        </Link>
        <Link href="/dashboard">
          <button className="ml-4 px-6 py-3 bg-gray-700 text-white rounded-lg">View Dashboard</button>
        </Link>
      </div>
    </div>
  )
}
