import { posts } from "@/content/career";

export function PostList() {
  return (
    <ol className="posts">
      {posts.map(({ where, role, place, when, notes }) => (
        <li key={where}>
          <p className="posts-when">{when}</p>
          <div>
            <h3>
              {role}, {where}
            </h3>
            {place && <p className="posts-place">{place}</p>}
            <ul>
              {notes.map((note) => (
                <li key={note}>{note}</li>
              ))}
            </ul>
          </div>
        </li>
      ))}
    </ol>
  );
}
