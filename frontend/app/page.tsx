export default function Home() {
  return (
    <main className="flex min-h-screen flex-col items-center justify-center gap-4 bg-zinc-50 dark:bg-black">
      <h1 className="text-3xl font-bold text-zinc-900 dark:text-zinc-50">
        AG-UI Hello
      </h1>
      <p className="text-zinc-500 dark:text-zinc-400">
        Open the sidebar, send a message, then watch the{" "}
        <span className="font-mono text-sm text-zinc-700 dark:text-zinc-300">
          Network
        </span>{" "}
        tab in DevTools.
      </p>
    </main>
  );
}
