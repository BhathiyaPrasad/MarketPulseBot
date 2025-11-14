import type { Metadata } from 'next'
import './globals.css'

export const metadata: Metadata = {
  title: 'Economic News Chatbot',
  description: 'Ask questions about the latest economic news',
}

export default function RootLayout({
  children,
}: {
  children: React.ReactNode
}) {
  return (
    <html lang="en">
      <body>{children}</body>
    </html>
  )
}

