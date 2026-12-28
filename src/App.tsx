import { useEffect, useRef } from 'react';

export default function App() {
  const iframeRef = useRef<HTMLIFrameElement>(null);

  useEffect(() => {
    const focusGame = () => {
      try {
        iframeRef.current?.contentWindow?.focus();
      } catch {
        // Ignore cross-context focus errors if any
      }
    };

    window.addEventListener('focus', focusGame);
    window.addEventListener('pointerdown', focusGame);
    return () => {
      window.removeEventListener('focus', focusGame);
      window.removeEventListener('pointerdown', focusGame);
    };
  }, []);

  return (
    <main className="fixed inset-0 w-screen h-screen bg-[#0B0D13] overflow-hidden">
      <iframe
        ref={iframeRef}
        src="/kadim-yarik.html"
        title="Kadim Yarık: Çoklu Evren"
        onLoad={() => {
          try {
            iframeRef.current?.contentWindow?.focus();
          } catch {
            // Ignore focus error
          }
        }}
        allow="autoplay; fullscreen; gamepad"
        className="w-full h-full border-0 block bg-[#0B0D13]"
      />
    </main>
  );
}
