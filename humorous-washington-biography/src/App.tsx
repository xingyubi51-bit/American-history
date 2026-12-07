import { useEffect, useState } from "react";
import { chapters } from "./data/chapters";
import { ChapterView } from "./components/ChapterView";
import { Ending, Myths, Quiz, Stats } from "./components/Extras";
import { cn } from "./utils/cn";

const navItems = [
  ...chapters.map((c) => ({ id: c.id, label: c.nav })),
  { id: "myths", label: "辟谣" },
  { id: "quiz", label: "互动" },
];

function useScrollState() {
  const [progress, setProgress] = useState(0);
  const [active, setActive] = useState("");
  useEffect(() => {
    const onScroll = () => {
      const h = document.documentElement;
      const max = h.scrollHeight - h.clientHeight;
      setProgress(max > 0 ? (h.scrollTop / max) * 100 : 0);
      let cur = "";
      document.querySelectorAll<HTMLElement>("[data-chapter]").forEach((el) => {
        if (el.getBoundingClientRect().top < window.innerHeight * 0.4) cur = el.id;
      });
      setActive(cur);
    };
    onScroll();
    window.addEventListener("scroll", onScroll, { passive: true });
    window.addEventListener("resize", onScroll);
    return () => {
      window.removeEventListener("scroll", onScroll);
      window.removeEventListener("resize", onScroll);
    };
  }, []);
  return { progress, active };
}

export default function App() {
  const { progress, active } = useScrollState();

  return (
    <div className="min-h-screen font-serif-cn">
      {/* 阅读进度条 */}
      <div className="fixed left-0 top-0 z-50 h-1 w-full bg-transparent">
        <div className="h-full bg-brick transition-[width] duration-150" style={{ width: `${progress}%` }} />
      </div>

      {/* 右侧章节导航(大屏) */}
      <nav
        aria-label="章节导航"
        className={cn(
          "fixed right-4 top-1/2 z-40 hidden -translate-y-1/2 flex-col items-end gap-1.5 font-sans-cn xl:flex",
          active ? "opacity-100" : "pointer-events-none opacity-0",
          "transition-opacity",
        )}
      >
        {navItems.map((n) => (
          <a
            key={n.id}
            href={`#${n.id}`}
            className={cn(
              "group flex items-center gap-2 text-xs",
              active === n.id ? "font-bold text-brick" : "text-ink/45 hover:text-ink",
            )}
          >
            <span
              className={cn(
                "opacity-0 transition group-hover:opacity-100",
                active === n.id && "opacity-100",
              )}
            >
              {n.label}
            </span>
            <span
              className={cn(
                "block rounded-full transition-all",
                active === n.id ? "h-2.5 w-2.5 bg-brick" : "h-1.5 w-1.5 bg-ink/30 group-hover:bg-ink",
              )}
            />
          </a>
        ))}
      </nav>

      {/* Hero */}
      <header className="relative flex min-h-screen flex-col items-center justify-center overflow-hidden bg-ink px-6 py-24 text-center text-paper">
        <div
          aria-hidden
          className="pointer-events-none absolute inset-0 opacity-[0.07]"
          style={{
            backgroundImage:
              "repeating-linear-gradient(45deg, #fff 0 2px, transparent 2px 22px)",
          }}
        />
        <div
          aria-hidden
          className="pointer-events-none absolute -bottom-40 left-1/2 h-[28rem] w-[28rem] -translate-x-1/2 rounded-full bg-brick/30 blur-3xl"
        />
        <div className="relative max-w-3xl">
          <div className="font-sans-cn text-xs font-bold tracking-[0.5em] text-gold md:text-sm">
            1732 — 1799 · 第二人称穿越体
          </div>
          <h1 className="mt-6 text-5xl font-black leading-tight md:text-7xl">
            我华盛顿,
            <br />
            <span className="text-gold">真不想当国王</span>
          </h1>
          <p className="mx-auto mt-10 max-w-xl text-[17px] leading-[2] text-paper/85 md:text-xl">
            你带着一支穷到没鞋穿的军队,打赢了当时的世界第一强国。
            <br />
            然后所有人都求你当国王,而你只想回家种地。
          </p>
          <p className="mx-auto mt-6 max-w-xl text-[17px] leading-[2] text-paper/70 md:text-lg">
            一觉醒来,你变成了1732年弗吉尼亚的一个婴儿。
            <br />
            你的名字叫乔治·华盛顿。
          </p>
          <a
            href="#c1"
            className="mt-12 inline-flex flex-col items-center font-sans-cn text-sm text-paper/70 transition hover:text-gold"
          >
            开始你的一生
            <span className="floaty mt-2 text-2xl">↓</span>
          </a>
        </div>
      </header>

      {chapters.map((c, i) => (
        <ChapterView key={c.id} ch={c} index={i} />
      ))}

      <Myths />
      <Stats />
      <Quiz />
      <Ending />
    </div>
  );
}
