import { Routes, Route } from 'react-router-dom'
import CoachPage from './pages/CoachPage.jsx'
import PlanPage from './pages/PlanPage.jsx'
import DipRehearsalPage from './pages/DipRehearsalPage.jsx'
import ConsentPage from './pages/ConsentPage.jsx'

export default function App() {
  return (
    <Routes>
      <Route path="/" element={<CoachPage />} />
      <Route path="/plan" element={<PlanPage />} />
      <Route path="/dip-rehearsal" element={<DipRehearsalPage />} />
      <Route path="/consent" element={<ConsentPage />} />
    </Routes>
  )
}
