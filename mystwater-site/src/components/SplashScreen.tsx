import { useCallback, useEffect, useRef, useState } from 'react';
import { asset } from '../lib/asset';
import { LiquidGlassLogo } from './liquid-glass-logo';

const CHIME_SRC = 'assets/audio/myst-splash.wav';
const AUTO_DISMISS_MS = 5000;

/**
 * SplashScreen — full-screen, MYST-coloured intro shown when the app opens.
 * Presented as a dialog (role="dialog", aria-modal="true") so screen readers
 * announce it. The Skip button is always visible. Auto-dismiss fires after
 * 5 seconds unless the user is interacting (focus/hover) or prefers reduced
 * motion. The page behind is made inert while the dialog is open; focus
 * returns to the skip link on close. No body scroll lock.
 */
export default function SplashScreen({ onDone }: { onDone: () => void }) {
  const [closing, setClosing] = useState(false);
  const closingRef = useRef(false);
  const audioRef = useRef<HTMLAudioElement | null>(null);
  const mutedRef = useRef(false);
  const timerRef = useRef<number | null>(null);
  const dialogRef = useRef<HTMLDivElement | null>(null);
  const skipButtonRef = useRef<HTMLButtonElement | null>(null);
  const previousInert = useRef<HTMLElement | null>(null);

  const playChime = useCallback(() => {
    if (mutedRef.current) return;
    if (typeof window === 'undefined' || typeof window.Audio !== 'function') return;
    try {
      const player = audioRef.current ?? new Audio(asset(CHIME_SRC));
      audioRef.current = player;
      player.volume = 0.6;
      const started = player.play() as unknown;
      if (started && typeof (started as Promise<void>).catch === 'function') {
        (started as Promise<void>).catch(() => {
          // Autoplay blocked before a user gesture — will retry on first tap.
        });
      }
    } catch {
      // Audio unavailable — intro runs silently.
    }
  }, []);

  const toggleMute = useCallback(() => {
    mutedRef.current = !mutedRef.current;
    try {
      audioRef.current?.pause();
      if (audioRef.current) audioRef.current.currentTime = 0;
    } catch {
      /* media element not supported — nothing to mute */
    }
  }, []);

  const startAutoDismiss = useCallback(() => {
    if (timerRef.current !== null) return;
    // Only auto-dismiss when reduced motion is not requested.
    if (typeof window !== 'undefined' &&
      window.matchMedia('(prefers-reduced-motion: reduce)').matches) {
      return;
    }
    timerRef.current = window.setTimeout(() => {
      requestDone();
    }, AUTO_DISMISS_MS);
  }, []);

  const clearAutoDismiss = useCallback(() => {
    if (timerRef.current !== null) {
      window.clearTimeout(timerRef.current);
      timerRef.current = null;
    }
  }, []);

  const requestDone = useCallback(() => {
    if (closingRef.current) return;
    closingRef.current = true;
    clearAutoDismiss();
    setClosing(true);
    window.setTimeout(() => {
      restorePage();
      onDone();
    }, 280); // match the fade-out, then unmount
  }, [onDone, clearAutoDismiss]);

  const restorePage = useCallback(() => {
    // Remove inert from the page behind
    if (previousInert.current) {
      previousInert.current.removeAttribute('inert');
      previousInert.current = null;
    }
    // Return focus to the skip link
    const skipLink = document.querySelector('.skip-link') as HTMLElement | null;
    if (skipLink) {
      skipLink.focus();
    }
    // Clean up focus trap listener
    window.removeEventListener('keydown', trapFocus);
  }, []);

  const trapFocus = useCallback((event: KeyboardEvent) => {
    if (!dialogRef.current || !skipButtonRef.current) return;
    // Keep Tab inside the dialog: Skip button → mute (keyboard) → back to Skip
    if (event.key === 'Tab') {
      event.preventDefault();
      skipButtonRef.current?.focus();
    }
  }, []);

  // Make page behind inert when dialog opens; focus the Skip button.
  useEffect(() => {
    const root = document.getElementById('root');
    if (root && !root.hasAttribute('inert')) {
      root.setAttribute('inert', 'true');
      previousInert.current = root;
    }
    skipButtonRef.current?.focus();
    startAutoDismiss();
    return () => {
      // Cleanup on unmount: always restore page
      restorePage();
    };
  }, [startAutoDismiss, restorePage]);

  // Play the chime with the animation (may be blocked until first gesture).
  useEffect(() => {
    playChime();
  }, [playChime]);

  // Pause auto-dismiss on focus/hover; resume on blur/mouse leave.
  useEffect(() => {
    const el = dialogRef.current;
    if (!el) return;
    const onFocus = clearAutoDismiss;
    const onBlur = startAutoDismiss;
    el.addEventListener('focus', onFocus, true);
    el.addEventListener('blur', onBlur, true);
    el.addEventListener('mouseenter', clearAutoDismiss);
    el.addEventListener('mouseleave', startAutoDismiss);
    return () => {
      el.removeEventListener('focus', onFocus, true);
      el.removeEventListener('blur', onBlur, true);
      el.removeEventListener('mouseenter', clearAutoDismiss);
      el.removeEventListener('mouseleave', startAutoDismiss);
    };
  }, [startAutoDismiss, clearAutoDismiss]);

  // Keyboard: Escape/Enter/Space dismisses; M mutes.
  useEffect(() => {
    const onKey = (event: KeyboardEvent) => {
      if (event.key === 'Escape' || event.key === 'Enter' || event.key === ' ') {
        event.preventDefault();
        requestDone();
      }
      if (event.key === 'm' || event.key === 'M') toggleMute();
    };
    window.addEventListener('keydown', onKey);
    return () => window.removeEventListener('keydown', onKey);
  }, [requestDone, toggleMute]);

  return (
    <div
      ref={dialogRef}
      className={`splash${closing ? ' is-closing' : ''}`}
      role="dialog"
      aria-modal="true"
      aria-label="Myst Water intro — skip to the website"
      onPointerDown={() => {
        playChime(); // user gesture: unlock/retry the blocked chime
        requestDone();
      }}
      onKeyDown={(event) => {
        if (event.key === 'Escape' || event.key === 'Enter' || event.key === ' ') {
          event.preventDefault();
          requestDone();
        }
        if (event.key === 'm' || event.key === 'M') toggleMute();
      }}
    >
      <button
        ref={skipButtonRef}
        type="button"
        className="splash-skip"
        onClick={requestDone}
      >
        Skip intro
      </button>
      <div className="splash-glow splash-glow--top" aria-hidden="true" />
      <div className="splash-glow splash-glow--bottom" aria-hidden="true" />
      <div className="splash-inner">
        <LiquidGlassLogo
          logo={asset('assets/myst-logo.jpg')}
          ending="logo"
          theme="dark"
          depth={2.9}
          style={{ height: 480 }}
          onFinish={requestDone}
        />
        <p className="splash-hint">Tap anywhere to continue</p>
      </div>
    </div>
  );
}
