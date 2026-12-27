import type { Metadata } from "next";
import { CastList } from "@/components/work/cast-list";
import { pageMeta } from "@/content/meta";
import { allWork, clients, headliners, own } from "@/content/work";

export const metadata: Metadata = pageMeta({
  title: "Work",
  description: `All ${allWork.length} projects by Ramdan: apps, a game, a Minecraft world and websites for clients.`,
  path: "/projects",
  share: "projects",
  alt: "Four shadow puppets in a row: a teacher, a boar, a knight and the tree of life.",
});

export default function ProjectsPage() {
  return (
    <div className="cast" data-scene="row" data-night="yes">
      <header className="cast-words" data-read>
        <h1>The cast</h1>
        <p>
          {allWork.length} projects, each with a character of its own. Four of
          them carry the night.
        </p>
      </header>
      <CastList works={headliners} lead />
      <h2>My own, on a smaller scale</h2>
      <CastList works={own} />
      <h2>For clients and communities</h2>
      <CastList works={clients} />
    </div>
  );
}
