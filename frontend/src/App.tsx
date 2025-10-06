import { useState, useEffect } from 'react'
import './App.css'
import type { Task, TaskCreate } from './types/task'

function App() {
  const [tasks, setTasks] = useState<Task[]>([])
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState<string | null>(null)
  const [title, setTitle] = useState('')
  const [description, setDescription] = useState('')
  const [submitting, setSubmitting] = useState(false)

  // Fetch tasks on component mount
  useEffect(() => {
    fetchTasks()
  }, [])

  const fetchTasks = async () => {
    try {
      setLoading(true)
      setError(null)
      const response = await fetch('/tasks')
      if (!response.ok) {
        throw new Error(`Failed to fetch tasks: ${response.statusText}`)
      }
      const data = await response.json()
      setTasks(data)
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Failed to load tasks')
    } finally {
      setLoading(false)
    }
  }

  const createTask = async (e: React.FormEvent) => {
    e.preventDefault()
    if (!title.trim()) return

    try {
      setSubmitting(true)
      setError(null)
      const newTask: TaskCreate = {
        title: title.trim(),
        description: description.trim() || undefined,
        completed: false
      }

      const response = await fetch('/tasks', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify(newTask),
      })

      if (!response.ok) {
        throw new Error(`Failed to create task: ${response.statusText}`)
      }

      const createdTask = await response.json()
      setTasks([...tasks, createdTask])
      setTitle('')
      setDescription('')
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Failed to create task')
    } finally {
      setSubmitting(false)
    }
  }

  const toggleTask = async (task: Task) => {
    try {
      setError(null)
      const updatedTask = { ...task, completed: !task.completed }

      const response = await fetch(`/tasks/${task.id}`, {
        method: 'PUT',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify(updatedTask),
      })

      if (!response.ok) {
        throw new Error(`Failed to update task: ${response.statusText}`)
      }

      const updated = await response.json()
      setTasks(tasks.map(t => t.id === task.id ? updated : t))
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Failed to update task')
    }
  }

  const deleteTask = async (id: number) => {
    try {
      setError(null)
      const response = await fetch(`/tasks/${id}`, {
        method: 'DELETE',
      })

      if (!response.ok) {
        throw new Error(`Failed to delete task: ${response.statusText}`)
      }

      setTasks(tasks.filter(t => t.id !== id))
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Failed to delete task')
    }
  }

  const totalTasks = tasks.length
  const completedTasks = tasks.filter(t => t.completed).length
  const pendingTasks = totalTasks - completedTasks

  return (
    <div className="app">
      <header className="header">
        <div className="header-content">
          <div className="logo-section">
            <div className="logo-circle">
              <span className="logo-text">HS</span>
            </div>
            <h1 className="header-title">Hackerspace Valencia</h1>
          </div>
          <h2 className="subtitle">Task Manager</h2>
        </div>
      </header>

      <main className="main-content">
        <div className="container">
          {error && (
            <div className="error-message">
              <strong>Error:</strong> {error}
            </div>
          )}

          <div className="stats">
            <div className="stat-card">
              <div className="stat-value">{totalTasks}</div>
              <div className="stat-label">Total</div>
            </div>
            <div className="stat-card stat-completed">
              <div className="stat-value">{completedTasks}</div>
              <div className="stat-label">Completed</div>
            </div>
            <div className="stat-card stat-pending">
              <div className="stat-value">{pendingTasks}</div>
              <div className="stat-label">Pending</div>
            </div>
          </div>

          <form onSubmit={createTask} className="task-form">
            <h3 className="form-title">Create New Task</h3>
            <div className="form-group">
              <input
                type="text"
                placeholder="Task title *"
                value={title}
                onChange={(e) => setTitle(e.target.value)}
                className="form-input"
                required
                disabled={submitting}
              />
            </div>
            <div className="form-group">
              <textarea
                placeholder="Description (optional)"
                value={description}
                onChange={(e) => setDescription(e.target.value)}
                className="form-textarea"
                rows={3}
                disabled={submitting}
              />
            </div>
            <button type="submit" className="btn btn-primary" disabled={submitting}>
              {submitting ? 'Creating...' : 'Create Task'}
            </button>
          </form>

          <div className="tasks-section">
            <h3 className="section-title">Tasks</h3>
            {loading ? (
              <div className="loading">Loading tasks...</div>
            ) : tasks.length === 0 ? (
              <div className="empty-state">
                No tasks yet. Create your first task above!
              </div>
            ) : (
              <div className="tasks-list">
                {tasks.map((task) => (
                  <div
                    key={task.id}
                    className={`task-card ${task.completed ? 'completed' : ''}`}
                  >
                    <div
                      className="task-content"
                      onClick={() => toggleTask(task)}
                    >
                      <div className="task-checkbox">
                        {task.completed && <span className="checkmark">✓</span>}
                      </div>
                      <div className="task-info">
                        <h4 className="task-title">{task.title}</h4>
                        {task.description && (
                          <p className="task-description">{task.description}</p>
                        )}
                      </div>
                    </div>
                    <button
                      onClick={() => deleteTask(task.id)}
                      className="btn btn-delete"
                      aria-label="Delete task"
                    >
                      ×
                    </button>
                  </div>
                ))}
              </div>
            )}
          </div>
        </div>
      </main>

      <footer className="footer">
        <div className="footer-content">
          <div className="footer-links">
            <a
              href="https://github.com/HackerspaceVLC/taller-ia-agentes"
              target="_blank"
              rel="noopener noreferrer"
              className="footer-link"
            >
              GitHub
            </a>
            <span className="footer-separator">•</span>
            <a
              href="http://localhost:8000/docs"
              target="_blank"
              rel="noopener noreferrer"
              className="footer-link"
            >
              API Docs
            </a>
          </div>
          <p className="footer-text">
            Built with React + TypeScript + Vite
          </p>
        </div>
      </footer>
    </div>
  )
}

export default App
