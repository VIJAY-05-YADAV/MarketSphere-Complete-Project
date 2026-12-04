import './globals.css';import type {Metadata} from 'next';
export const metadata:Metadata={title:'MarketSphere | Commerce Command Center',description:'Multi-vendor commerce, inventory and order platform'};
export default function RootLayout({children}:{children:React.ReactNode}){return <html lang="en"><body>{children}</body></html>}
