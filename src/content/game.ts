const RELEASE =
  "https://github.com/dadanisme/portofolio-website/releases/download/titik-malam-1.5";

export const downloads = [
  {
    system: "Mac",
    file: `${RELEASE}/titik-malam-1.5-mac.zip`,
    size: "276 MB",
    needs: "macOS 11 or later. On an Intel Mac, 10.15 or later.",
    warning:
      "Apple has not notarised the app, so your Mac blocks it the first time.",
    steps: [
      "Unzip it, double-click Titik Malam and close the warning.",
      "Open System Settings, then Privacy & Security. Scroll to Security, click Open Anyway and enter your password.",
      "The button disappears after about an hour. If it is gone, start again at step 1.",
    ],
  },
  {
    system: "Windows",
    file: `${RELEASE}/titik-malam-1.5-windows.zip`,
    size: "256 MB",
    needs: "Windows 10 or 11, 64-bit.",
    warning:
      "This one is an untested beta: it has never run on a real PC. If you try it, tell me how it went.",
    steps: [
      "Right-click the zip, choose Extract All and open the folder.",
      "Double-click Titik Malam.",
      "If Windows says it protected your PC, click More info, then Run anyway.",
    ],
  },
] as const;
