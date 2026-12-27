"use client";

import { useRef, useState } from "react";
import { useStage } from "@/components/stage/use-stage";
import { troupe, troupeSize, type Role } from "@/content/site";

/** The agents by role. Calling a role makes its soldiers jump on the stage. */
export function Troupe() {
  const list = useRef<HTMLDivElement>(null);
  const [called, setCalled] = useState<Role | null>(null);
  const staged = useStage();

  const call = (role: Role | null) => {
    setCalled(role);
    const section = list.current?.closest("[data-scene]");
    const detail = role ?? undefined;
    section?.dispatchEvent(new CustomEvent("troupe:call", { detail }));
    window.dispatchEvent(new Event("stage:wake"));
  };

  return (
    <div className="troupe" ref={list} data-part="depart">
      <h3>The troupe tonight</h3>
      <p>
        {staged
          ? "Press a role to call its agents out of the march."
          : "This is who marches behind the cloth."}
      </p>
      <ul>
        {troupe.map(({ id, count, name, does }) => {
          const role = (
            <>
              <b>{count}</b>
              <span>
                {name} <small>{does}</small>
              </span>
            </>
          );
          return (
            <li key={id}>
              {staged ? (
                <button
                  type="button"
                  className="troupe-role"
                  aria-pressed={called === id}
                  onClick={() => call(called === id ? null : id)}
                >
                  {role}
                </button>
              ) : (
                <p className="troupe-role">{role}</p>
              )}
            </li>
          );
        })}
      </ul>
      <p className="troupe-count">
        {troupeSize} agents, counted on 27 December 2026.
      </p>
    </div>
  );
}
