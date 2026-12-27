import { Picture } from "@/components/media/picture";
import { media } from "@/content/media";
import { mediaFolder, type Work } from "@/content/work";

const WIDE = "(min-width: 900px) 72vw, 100vw";
const PHONE = "(min-width: 900px) 18vw, 45vw";

/** Real screens in full colour: phones on rods, wide ones left and right. */
export function WorkScreens({ work }: { work: Work }) {
  const folder = mediaFolder(work.slug);
  const isPhone = (name: string) => media(folder, name).kind === "phone";
  const wide = work.media.filter((name) => !isPhone(name));
  const phones = work.media.filter(isPhone);
  if (!work.media.length) return null;
  return (
    <section className="screens" aria-label="Pictures">
      {phones.length > 1 && (
        <Phones folder={folder} names={phones} />
      )}
      {wide.length > 0 && (
        <ul className="screens-wide">
          {wide.map((name) => (
            <li key={name} className="plate">
              <Picture slug={folder} name={name} sizes={WIDE} />
            </li>
          ))}
          {phones.length === 1 && (
            <li className="plate plate-phone">
              <Picture slug={folder} name={phones[0]} sizes={PHONE} />
            </li>
          )}
        </ul>
      )}
    </section>
  );
}

function Phones({ folder, names }: { folder: string; names: string[] }) {
  return (
    <ul className="screens-phones">
      {names.map((name) => (
        <li key={name} className="screen">
          <Picture slug={folder} name={name} sizes={PHONE} />
        </li>
      ))}
    </ul>
  );
}
