export default function Home() {
  return (
    <main className="flex min-h-screen flex-col items-center justify-center p-8 md:p-24 bg-black">
      
      <div className="text-center z-10 max-w-5xl w-full flex flex-col items-center justify-center">
        
        <h1 className="text-4xl md:text-6xl font-bold tracking-[0.2em] md:tracking-[0.3em] mb-6 text-white uppercase">
          FreeThinkers.AI
        </h1>
        
        <p className="text-xl md:text-2xl tracking-widest text-gray-300 mb-12 uppercase">
          The 9-Year Marathon
        </p>
        
        {/* The Horizon Line */}
        <div className="w-32 h-[1px] bg-white/20 mb-12"></div>
        
        <div className="flex flex-col gap-2 text-sm md:text-base tracking-[0.2em] text-gray-500 uppercase">
          <p>One Image.</p>
          <p>Every Day.</p>
          <p>No Exceptions.</p>
        </div>

      </div>

    </main>
  );
}