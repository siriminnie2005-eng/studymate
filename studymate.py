import React from 'react';

export const LogoIcon: React.FC = () => (
 <svg width="28" height="28" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg">
    <path d="M12 2L2 7V17L12 22L22 17V7L12 2Z" stroke="url(#paint0_linear_1_2)" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round"/>
    <path d="M2 7L12 12M12 12L22 7M12 12V22M12 2L17 4.5V14.5L12 12" stroke="url(#paint1_linear_1_2)" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round"/>
    <defs>
      <linearGradient id="paint0_linear_1_2" x1="2" y1="2" x2="22" y2="22" gradientUnits="userSpaceOnUse">
        <stop stopColor="#38bdf8"/>
        <stop offset="1" stopColor="#34d399"/>
      </linearGradient>
      <linearGradient id="paint1_linear_1_2" x1="2" y1="7" x2="22" y2="17" gradientUnits="userSpaceOnUse">
        <stop stopColor="#38bdf8" stopOpacity="0.8"/>
        <stop offset="1" stopColor="#34d399" stopOpacity="0.8"/>
      </linearGradient>
    </defs>
  </svg>
);


export const UploadIcon: React.FC = () => (
  <svg className="w-5 h-5 mr-2" fill="none" stroke="currentColor" viewBox="0 0 24 24" xmlns="http://www.w3.org/2000/svg">
    <path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M4 16v1a3 3 0 003 3h10a3 3 0 003-3v-1m-4-8l-4-4m0 0L8 8m4-4v12"></path>
  </svg>
);

export const ResetIcon: React.FC = () => (
  <svg className="w-5 h-5 mr-2" fill="none" stroke="currentColor" viewBox="0 0 24 24" xmlns="http://www.w3.org/2000/svg">
    <path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M19 7l-.867 12.142A2 2 0 0116.138 21H7.862a2 2 0 01-1.995-1.858L5 7m5 4v6m4-6v6m1-10V4a1 1 0 00-1-1h-4a1 1 0 00-1 1v3M4 7h16"></path>
  </svg>
);

export const DocumentIcon: React.FC = () => (
  <svg className="w-5 h-5 text-slate-500 flex-shrink-0" fill="none" stroke="currentColor" viewBox="0 0 24 24" xmlns="http://www.w3.org/2000/svg">
    <path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M7 21h10a2 2 0 002-2V9.414a1 1 0 00-.293-.707l-5.414-5.414A1 1 0 0012.586 3H7a2 2 0 00-2 2v14a2 2 0 002 2z"></path>
  </svg>
);

export const SendIcon: React.FC = () => (
  <svg className="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24" xmlns="http://www.w3.org/2000/svg">
    <path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M5 13l4 4L19 7"></path>
  </svg>
);

export const UserIcon: React.FC = () => (
  <svg className="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24" xmlns="http://www.w3.org/2000/svg">
    <path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M16 7a4 4 0 11-8 0 4 4 0 018 0zM12 14a7 7 0 00-7 7h14a7 7 0 00-7-7z"></path>
  </svg>
);

export const ModelIcon: React.FC = () => (
  <svg className="w-5 h-5 text-white" fill="none" stroke="currentColor" viewBox="0 0 24 24" xmlns="http://www.w3.org/2000/svg">
    <path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M5 3v4M3 5h4M6 17v4m-2-2h4m5-16l2.286 6.857L21 12l-5.714 2.143L13 21l-2.286-6.857L5 12l5.714-2.143L13 3z"></path>
  </svg>
);

export const ContextIcon: React.FC = () => (
    <svg className="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24" xmlns="http://www.w3.org/2000/svg">
      <path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M13 16h-1v-4h-1m1-4h.01M21 12a9 9 0 11-18 0 9 9 0 0118 0z"></path>
    </svg>
);

export const SpinnerIcon: React.FC = () => (
    <svg className="animate-spin -ml-1 mr-3 h-5 w-5 text-white" xmlns="http://www.w3.org/2000/svg" fill="none" viewBox="0 0 24 24">
        <circle className="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" strokeWidth="4"></circle>
        <path className="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4zm2 5.291A7.962 7.962 0 014 12H0c0 3.042 1.135 5.824 3 7.938l3-2.647z"></path>
    </svg>
);

import React, { useState, useRef, useEffect, useCallback } from 'react';
import { DocumentChunk, ChatMessage } from '../types';
import { SendIcon, UserIcon, ModelIcon, ContextIcon, SpinnerIcon } from './Icons';
import Markdown from 'react-markdown';

interface ChatInterfaceProps {
  chatHistory: ChatMessage[];
  setChatHistory: React.Dispatch<React.SetStateAction<ChatMessage[]>>;
  documents: DocumentChunk[];
  generateAnswer: (query: string, context: string) => Promise<{ answer: string; context: string }>;
  isGenerating: boolean;
}

const ContextExpander: React.FC<{ context: string }> = ({ context }) => {
  return (
    <details className="mt-2 text-xs text-slate-400">
      <summary className="cursor-pointer flex items-center hover:text-slate-300">
        <ContextIcon />
        <span className="ml-1">View Retrieved Context</span>
      </summary>
      <div className="mt-2 p-3 bg-slate-800/50 border border-slate-700 rounded-md max-h-48 overflow-y-auto">
        <p className="whitespace-pre-wrap">{context}</p>
      </div>
    </details>
  );
};

const ChatInterface: React.FC<ChatInterfaceProps> = ({
  chatHistory,
  setChatHistory,
  documents,
  generateAnswer,
  isGenerating,
}) => {
  const [userInput, setUserInput] = useState('');
  const chatContainerRef = useRef<HTMLDivElement>(null);

  useEffect(() => {
    chatContainerRef.current?.scrollTo({
        top: chatContainerRef.current.scrollHeight,
        behavior: 'smooth'
    });
  }, [chatHistory]);

  const retrieveRelevantChunks = useCallback((query: string, chunks: DocumentChunk[], k: number = 15): string => {
    const queryWords = new Set(query.toLowerCase().split(/\s+/).filter(w => w.length > 2));
    
    const scoredChunks = chunks.map(chunk => {
      let score = 0;
      const chunkWords = new Set(chunk.content.toLowerCase().split(/\s+/));
      for (const word of queryWords) {
        if (chunkWords.has(word)) {
          score++;
        }
      }
      return { ...chunk, score };
    });

    const relevantChunks = scoredChunks
      .filter(chunk => chunk.score > 0)
      .sort((a, b) => b.score - a.score)
      .slice(0, k);
    
    return relevantChunks.map(chunk => chunk.content).join('\n---\n');
  }, []);

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    const query = userInput.trim();
    if (!query || isGenerating || documents.length === 0) return;

    const userMessage: ChatMessage = { role: 'user', text: query };
    setChatHistory(prev => [...prev, userMessage]);
    setUserInput('');

    const context = retrieveRelevantChunks(query, documents);

    if (!context) {
        setChatHistory(prev => [...prev, { role: 'model', text: "I couldn't find any relevant information in the uploaded documents to answer your question." }]);
        return;
    }

    const { answer, context: usedContext } = await generateAnswer(query, context);
    
    setChatHistory(prev => [...prev, { role: 'model', text: answer, context: usedContext }]);
  };

  return (
    <div className="flex-1 flex flex-col bg-slate-900 overflow-hidden">
      <div ref={chatContainerRef} className="flex-1 p-6 space-y-6 overflow-y-auto">
        {chatHistory.map((message, index) => (
          <div key={index} className={`flex items-start gap-4 ${message.role === 'user' ? 'justify-end' : ''}`}>
            {message.role === 'model' && (
              <div className="flex-shrink-0 w-8 h-8 rounded-full bg-gradient-to-br from-sky-500 to-emerald-500 flex items-center justify-center">
                <ModelIcon />
              </div>
            )}
            <div className={`max-w-2xl p-4 rounded-xl ${message.role === 'user' ? 'bg-sky-700/80 text-white rounded-br-none' : 'bg-slate-800/90 text-slate-300 rounded-bl-none'}`}>
              <div className="prose prose-invert prose-p:my-1 prose-headings:text-slate-100 max-w-none">
                <Markdown>{message.text}</Markdown>
              </div>
              {message.role === 'model' && message.context && <ContextExpander context={message.context} />}
            </div>
             {message.role === 'user' && (
              <div className="flex-shrink-0 w-8 h-8 rounded-full bg-slate-600 flex items-center justify-center">
                <UserIcon />
              </div>
            )}
          </div>
        ))}
        {isGenerating && (
             <div className="flex items-start gap-4">
                 <div className="flex-shrink-0 w-8 h-8 rounded-full bg-gradient-to-br from-sky-500 to-emerald-500 flex items-center justify-center">
                    <ModelIcon />
                </div>
                 <div className="max-w-2xl p-4 rounded-xl bg-slate-800/90 rounded-bl-none">
                    <div className="flex items-center space-x-2 text-slate-400">
                        <SpinnerIcon />
                        <span>Thinking...</span>
                    </div>
                </div>
            </div>
        )}
      </div>

      <div className="p-4 border-t border-slate-700 bg-slate-800/50">
        <form onSubmit={handleSubmit} className="max-w-4xl mx-auto">
          <div className="relative">
            <textarea
              value={userInput}
              onChange={(e) => setUserInput(e.target.value)}
              onKeyDown={(e) => {
                if (e.key === 'Enter' && !e.shiftKey) {
                  e.preventDefault();
                  handleSubmit(e);
                }
              }}
              placeholder={documents.length > 0 ? "Ask a question about your documents..." : "Please upload documents to begin."}
              className="w-full bg-slate-700 text-slate-200 placeholder-slate-400 rounded-lg p-4 pr-16 resize-none focus:outline-none focus:ring-2 focus:ring-sky-500 transition"
              rows={1}
              disabled={isGenerating || documents.length === 0}
            />
            <button
              type="submit"
              disabled={isGenerating || !userInput || documents.length === 0}
              className="absolute right-3 top-1/2 -translate-y-1/2 p-2 rounded-full bg-sky-600 text-white hover:bg-sky-500 disabled:bg-slate-600 disabled:cursor-not-allowed transition-colors"
            >
              <SendIcon />
            </button>
          </div>
        </form>
      </div>
    </div>
  );
};

export default ChatInterface;

import React, { useRef } from 'react';
import { UploadIcon, ResetIcon, DocumentIcon, SpinnerIcon } from './Icons';

interface FileUploadSidebarProps {
  onProcess: (files: FileList) => void;
  onReset: () => void;
  isProcessing: boolean;
  processedFileNames: string[];
}

const FileUploadSidebar: React.FC<FileUploadSidebarProps> = ({
  onProcess,
  onReset,
  isProcessing,
  processedFileNames,
}) => {
  const fileInputRef = useRef<HTMLInputElement>(null);

  const handleFileChange = (event: React.ChangeEvent<HTMLInputElement>) => {
    if (event.target.files) {
      onProcess(event.target.files);
    }
  };

  const handleButtonClick = () => {
    fileInputRef.current?.click();
  };

  return (
    <aside className="w-80 flex-shrink-0 bg-slate-800/80 p-6 flex flex-col border-r border-slate-700">
      <h2 className="text-xl font-semibold mb-4 text-slate-200">Study Materials</h2>
      
      <input
        type="file"
        ref={fileInputRef}
        onChange={handleFileChange}
        className="hidden"
        accept=".pdf"
        multiple
        disabled={isProcessing}
      />
      
      <button
        onClick={handleButtonClick}
        disabled={isProcessing}
        className="w-full flex items-center justify-center px-4 py-3 mb-4 font-semibold text-white bg-sky-600 rounded-lg hover:bg-sky-500 disabled:bg-slate-600 disabled:cursor-not-allowed transition-colors duration-200 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-offset-slate-900 focus:ring-sky-500"
      >
        {isProcessing ? (
          <>
            <SpinnerIcon />
            Processing...
          </>
        ) : (
          <>
            <UploadIcon />
            Upload PDFs
          </>
        )}
      </button>

      {processedFileNames.length > 0 && (
        <div className="flex-grow overflow-y-auto mt-4 border-t border-slate-700 pt-4">
          <h3 className="text-lg font-semibold mb-3 text-slate-300">Processed Files:</h3>
          <ul className="space-y-2">
            {processedFileNames.map((name, index) => (
              <li key={index} className="flex items-center text-sm text-slate-400 bg-slate-700/50 p-2 rounded-md">
                <DocumentIcon />
                <span className="truncate ml-2">{name}</span>
              </li>
            ))}
          </ul>
        </div>
      )}

      <div className="mt-auto pt-4 border-t border-slate-700">
         <button
            onClick={onReset}
            disabled={isProcessing}
            className="w-full flex items-center justify-center px-4 py-2 text-sm font-medium text-slate-300 bg-slate-700 rounded-lg hover:bg-slate-600 disabled:opacity-50 transition-colors duration-200"
        >
            <ResetIcon />
            Clear & Reset
        </button>
      </div>
    </aside>
  );
};

export default FileUploadSidebar;

import { useState, useCallback } from 'react';
import { GoogleGenAI } from '@google/genai';

export const useGemini = () => {
  const [isLoading, setIsLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  const generateAnswer = useCallback(async (query: string, context: string) => {
    setIsLoading(true);
    setError(null);

    if (!process.env.API_KEY) {
      const errorMessage = "API key not found. Please ensure it's configured in your environment variables.";
      setError(errorMessage);
      setIsLoading(false);
      return { answer: errorMessage, context: '' };
    }

    try {
      const ai = new GoogleGenAI({ apiKey: process.env.API_KEY });
      
      const prompt = `Based on the following context, please provide a clear and concise answer to the question. If the answer is not available in the context, state that you cannot find the information in the provided documents. Do not make up information.

Context:
---
${context}
---

Question: ${query}

Answer:`;

      const response = await ai.models.generateContent({
        model: 'gemini-2.5-flash',
        contents: prompt,
      });
      
      const answer = response.text.trim();
      return { answer, context };
    } catch (e) {
      console.error("Error generating answer with Gemini:", e);
      const errorMessage = e instanceof Error ? e.message : 'An unknown error occurred while contacting the AI.';
      setError(errorMessage);
      return { answer: `Error: ${errorMessage}`, context: '' };
    } finally {
      setIsLoading(false);
    }
  }, []);

  return { generateAnswer, isLoading, error };
};

import * as pdfjsLib from 'pdfjs-dist/build/pdf';
import { DocumentChunk } from '../types';

// Set worker source for pdf.js
// This is crucial for it to work in a web environment.
// Using a CDN for simplicity.
pdfjsLib.GlobalWorkerOptions.workerSrc = `//cdnjs.cloudflare.com/ajax/libs/pdf.js/${pdfjsLib.version}/pdf.worker.mjs`;

async function extractTextFromPdf(file: File): Promise<string> {
  const arrayBuffer = await file.arrayBuffer();
  const pdf = await pdfjsLib.getDocument(arrayBuffer).promise;
  const numPages = pdf.numPages;
  let fullText = '';

  for (let i = 1; i <= numPages; i++) {
    const page = await pdf.getPage(i);
    const textContent = await page.getTextContent();
    const pageText = textContent.items.map(item => 'str' in item ? item.str : '').join(' ');
    fullText += pageText + '\n\n';
  }

  return fullText;
}

function chunkText(text: string, chunkSize: number = 500, chunkOverlap: number = 50): string[] {
  if (!text) return [];
  const chunks: string[] = [];
  const words = text.split(/\s+/); // Split by whitespace
  let i = 0;
  while (i < words.length) {
    const chunkWords = words.slice(i, i + chunkSize);
    chunks.push(chunkWords.join(' '));
    i += chunkSize - chunkOverlap;
  }
  return chunks;
}

export async function processPdfs(files: FileList): Promise<{ chunks: DocumentChunk[], fileNames: string[] }> {
    const allChunks: DocumentChunk[] = [];
    const fileNames: string[] = [];
    
    for (const file of Array.from(files)) {
        if (file.type !== 'application/pdf') {
            console.warn(`Skipping non-PDF file: ${file.name}`);
            continue;
        }
        try {
            const text = await extractTextFromPdf(file);
            const textChunks = chunkText(text);
            const documentChunks = textChunks.map(content => ({
                content,
                sourceFile: file.name
            }));
            allChunks.push(...documentChunks);
            fileNames.push(file.name);
        } catch (e) {
            console.error(`Error processing file ${file.name}:`, e);
            throw new Error(`Failed to process ${file.name}. Is it a valid PDF?`);
        }
    }
    
    if (allChunks.length === 0 && files.length > 0) {
        throw new Error("No text could be extracted from the provided PDF(s).");
    }

    return { chunks: allChunks, fileNames };
}

export interface DocumentChunk {
  content: string;
  sourceFile: string;
}

export interface ChatMessage {
  role: 'user' | 'model';
  text: string;
  context?: string; 
}
import React, { useState, useCallback } from 'react';
import { DocumentChunk, ChatMessage } from './types';
import { processPdfs } from './services/pdfProcessor';
import FileUploadSidebar from './components/FileUploadSidebar';
import ChatInterface from './components/ChatInterface';
import { useGemini } from './hooks/useGemini';
import { LogoIcon } from './components/Icons';

const App: React.FC = () => {
  const [documents, setDocuments] = useState<DocumentChunk[]>([]);
  const [processedFileNames, setProcessedFileNames] = useState<string[]>([]);
  const [isProcessingFiles, setIsProcessingFiles] = useState<boolean>(false);
  const [chatHistory, setChatHistory] = useState<ChatMessage[]>([]);
  const [error, setError] = useState<string | null>(null);

  const { generateAnswer, isLoading: isGenerating } = useGemini();

  const handleProcessFiles = async (files: FileList) => {
    if (files.length === 0) return;
    setIsProcessingFiles(true);
    setError(null);
    setChatHistory([]);

    try {
      const { chunks, fileNames } = await processPdfs(files);
      setDocuments(chunks);
      setProcessedFileNames(fileNames);
      setChatHistory([
        {
          role: 'model',
          text: `I've finished processing ${fileNames.length} document(s). Ask me anything about them!`,
        },
      ]);
    } catch (e) {
      const error = e instanceof Error ? e.message : 'An unknown error occurred during file processing.';
      setError(error);
      setDocuments([]);
      setProcessedFileNames([]);
    } finally {
      setIsProcessingFiles(false);
    }
  };

  const handleReset = useCallback(() => {
    setDocuments([]);
    setProcessedFileNames([]);
    setChatHistory([]);
    setError(null);
    setIsProcessingFiles(false);
  }, []);

  return (
    <div className="flex h-screen font-sans bg-slate-900 text-slate-100">
      <FileUploadSidebar
        onProcess={handleProcessFiles}
        onReset={handleReset}
        isProcessing={isProcessingFiles}
        processedFileNames={processedFileNames}
      />
      <main className="flex-1 flex flex-col h-screen">
        <header className="flex items-center justify-center p-4 border-b border-slate-700 bg-slate-800/50">
           <LogoIcon />
           <h1 className="text-2xl font-bold ml-3 text-transparent bg-clip-text bg-gradient-to-r from-sky-400 to-emerald-400">
              StudyMate AI
            </h1>
        </header>
        {error && (
          <div className="p-4 bg-red-500/20 text-red-300 border-b border-red-500/30">
            <p><span className="font-bold">Error:</span> {error}</p>
          </div>
        )}
        <ChatInterface
          chatHistory={chatHistory}
          setChatHistory={setChatHistory}
          documents={documents}
          generateAnswer={generateAnswer}
          isGenerating={isGenerating}
        />
      </main>
    </div>
  );
};

export default App;

<!DOCTYPE html>
<html lang="en">
  <head>
    <meta charset="UTF-g" />
    <link rel="icon" type="image/svg+xml" href="/vite.svg" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>StudyMate AI</title>
    <script src="https://cdn.tailwindcss.com"></script>
  <script type="importmap">
{
  "imports": {
    "react-dom/": "https://aistudiocdn.com/react-dom@^19.1.1/",
    "@google/genai": "https://aistudiocdn.com/@google/genai@^1.17.0",
    "react/": "https://aistudiocdn.com/react@^19.1.1/",
    "react": "https://aistudiocdn.com/react@^19.1.1",
    "react-markdown": "https://aistudiocdn.com/react-markdown@^10.1.0",
    "pdfjs-dist/": "https://aistudiocdn.com/pdfjs-dist@^5.4.149/"
  }
}
</script>
</head>
  <body class="bg-slate-900 text-slate-100">
    <div id="root"></div>
    <script type="module" src="/index.tsx"></script>
  </body>
</html>

{
  "name": "StudyMate AI",
  "description": "An AI-powered academic assistant that lets you upload PDF documents and ask questions about their content. Get concise, context-aware answers generated by Google's Gemini.",
  "requestFramePermissions": []
}

import React from 'react';
import ReactDOM from 'react-dom/client';
import App from './App';

const rootElement = document.getElementById('root');
if (!rootElement) {
  throw new Error("Could not find root element to mount to");
}

const root = ReactDOM.createRoot(rootElement);
root.render(
  <React.StrictMode>
    <App />
  </React.StrictMode>
);
