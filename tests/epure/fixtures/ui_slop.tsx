import { Inter } from 'next/font/google'
const inter = Inter({ subsets: ['latin'] })

export default function Landing() {
  return (
    <main className={`${inter.className} min-h-screen bg-gradient-to-br from-purple-600 via-indigo-600 to-blue-500`}>
      <section className="text-center py-24 animate-fade-in-up">
        <span className="text-xs uppercase tracking-widest text-purple-200">Introducing FlowAI</span>
        <h1 className="text-6xl font-bold bg-gradient-to-r from-violet-400 to-pink-400 bg-clip-text text-transparent tracking-tighter">
          Unlock your full potential with AI
        </h1>
        <p className="text-gray-400 mt-[18px]">Seamless, intuitive, and powerful workflows for modern teams.</p>
        <button className="rounded-xl shadow-purple-500/50 shadow-lg px-[22px] py-[13px] animate-bounce">Get started →</button>
        <p className="text-sm text-gray-400">Trusted by 10,000+ teams · No credit card · Cancel anytime</p>
      </section>
      <section className="grid grid-cols-3 gap-[18px] p-[30px] animate-fade-in-up">
        <div className="rounded-xl border shadow-xl p-[26px] backdrop-blur"><div>🚀</div><h3 className="text-lg">Lightning Fast</h3><p className="text-[15px]">Supercharge your productivity.</p></div>
        <div className="rounded-xl border shadow-xl p-[26px] backdrop-blur"><div>💡</div><h3 className="text-xl">Smart Insights</h3><p className="text-[13px]">Lorem ipsum dolor sit amet.</p></div>
        <div className="rounded-xl border shadow-xl p-[26px] backdrop-blur"><div>✅</div><h3 className="text-2xl">Enterprise Ready</h3><p className="text-[17px]">John Doe, CEO at Acme Corp</p></div>
      </section>
      <section className="animate-fade-in-up"><span className="text-3xl">01</span><span className="text-4xl">02</span></section>
      <footer className="animate-fade-in-up text-base text-5xl rounded-xl">Oops! Something went wrong.</footer>
    </main>
  )
}
