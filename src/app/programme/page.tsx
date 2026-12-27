import type { Metadata } from "next";
import Link from "next/link";
import { Still } from "@/components/media/still";
import { PostList } from "@/components/programme/post-list";
import { PrintButton } from "@/components/programme/print-button";
import { JsonLd } from "@/components/seo/json-ld";
import { education, skills } from "@/content/career";
import { pageMeta } from "@/content/meta";
import { profileSchema } from "@/content/schema";
import { site, troupeSize } from "@/content/site";
import { headliners } from "@/content/work";

export const metadata: Metadata = pageMeta({
  title: "Programme",
  description:
    "The CV of Muhamad Ramdan, software engineer from Indonesia: experience, projects, skills and education, ready to print.",
  path: "/programme",
  share: "home",
  alt: "The name Ramdan as leather letters around the tree of life, on a lamp-lit cloth.",
});

export default function ProgrammePage() {
  return (
    <article className="programme" data-scene="figure">
      <JsonLd data={profileSchema} />
      <div className="programme-sheet">
        <header>
          <h1>{site.altName}</h1>
          <p className="programme-role">
            Software engineer, team lead and director of {troupeSize} AI agents
          </p>
          <address>
            Indonesia, works remotely.{" "}
            <a href={`mailto:${site.email}`}>{site.email}</a>,{" "}
            <a href={site.links.github}>github.com/dadanisme</a>,{" "}
            <a href={site.links.linkedin}>linkedin.com/in/dadanisme</a>
          </address>
        </header>
        <section aria-labelledby="posts-title">
          <h2 id="posts-title">Experience</h2>
          <PostList />
        </section>
        <section aria-labelledby="main-work-title">
          <h2 id="main-work-title">Selected projects</h2>
          <dl>
            {headliners.map(({ slug, name, line }) => (
              <div key={slug}>
                <dt>
                  <Link href={`/projects/${slug}`}>{name}</Link>
                </dt>
                <dd>{line}</dd>
              </div>
            ))}
          </dl>
        </section>
        <section aria-labelledby="tools-title">
          <h2 id="tools-title">Skills</h2>
          <dl>
            {skills.map(([label, list]) => (
              <div key={label}>
                <dt>{label}</dt>
                <dd>{list}</dd>
              </div>
            ))}
          </dl>
        </section>
        <section aria-labelledby="education-title">
          <h2 id="education-title">Education</h2>
          <dl>
            <div>
              <dt>{education.when}</dt>
              <dd>
                {education.what}, {education.where}
              </dd>
            </div>
          </dl>
        </section>
      </div>
      <aside className="programme-side">
        <PrintButton />
        <div
          className="programme-tree mark"
          data-part="figure"
          data-puppet="kayon"
        >
          <Still puppet="kayon" />
        </div>
      </aside>
    </article>
  );
}
