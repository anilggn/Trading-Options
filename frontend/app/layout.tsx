import "./styles.css";
export const metadata = { title: "Trading Intelligence Journal", description: "Trading journal, analytics, risk and behavioural intelligence platform" };
export default function RootLayout({ children }: { children: React.ReactNode }) { return <html lang="en"><body>{children}</body></html>; }
