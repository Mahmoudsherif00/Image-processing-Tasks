<template>
  <div class="studio" data-theme="dark">
    <!-- 1. Initial State: Upload Screen -->
    <div v-if="!imageUploaded" class="studio__upload">
      <div class="upload-wrapper">
        <div
          class="upload-area"
          :class="{ dragging: isDragging }"
          @dragover.prevent="isDragging = true"
          @dragleave.prevent="isDragging = false"
          @drop.prevent="handleDrop"
        >
          <div class="upload-area__icon">
            <svg width="48" height="48" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5">
              <path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4" />
              <polyline points="17 8 12 3 7 8" />
              <line x1="12" y1="3" x2="12" y2="15" />
            </svg>
          </div>

          <h2 class="upload-area__title">Drag & Drop Image Here</h2>
          <p class="upload-area__text">or browse files from your computer</p>
          <input
            type="file"
            ref="fileInput"
            accept="image/png,image/jpeg,image/bmp,image/tiff"
            @change="handleFileSelect"
            class="upload-area__input"
          />
          <button class="btn btn--primary" @click="$refs.fileInput.click()">
            Browse Files
          </button>
          <div class="upload-area__meta">
            <span>Supported Formats: PNG, JPG, BMP, TIFF</span>
            <span>Max Size: 25MB · All processing runs locally</span>
          </div>
        </div>

        <button class="sample-btn" @click="loadSampleImage">
          Or load built-in Degraded Shapes Sample (great for Task 09 Morphology &amp; Segmentation)
        </button>
      </div>
    </div>

    <!-- 2. Workspace State -->
    <div v-else class="studio__workspace">
      <!-- Task Selection Sidebar -->
      <aside class="studio__sidebar">
        <div class="sidebar__header">
          <span class="sidebar__label">SELECT TASK</span>
        </div>
        <div class="sidebar__list">
          <button
            v-for="task in tasks"
            :key="task.id"
            class="sidebar__task"
            :class="{ active: selectedTask?.id === task.id }"
            @click="selectTask(task)"
          >
            <span class="sidebar__task-num">{{ String(task.id).padStart(2, '0') }}</span>
            <span class="sidebar__task-icon">{{ task.icon }}</span>
            <span class="sidebar__task-name">{{ task.shortTitle }}</span>
          </button>
        </div>

        <div class="sidebar__footer">
          <button class="sidebar__reset-btn" @click="resetWorkspace">
            <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
              <path d="M23 4v6h-6" />
              <path d="M20.49 15a9 9 0 1 1-2.12-9.36L23 10" />
            </svg>
            Upload New Image
          </button>
        </div>
      </aside>

      <!-- Main Workspace Center -->
      <main class="studio__main">
        <!-- Error Banner -->
        <div v-if="errorMessage" class="error-banner">
          <span class="error-banner__icon">⚠️</span>
          <span class="error-banner__text">{{ errorMessage }}</span>
          <button class="error-banner__close" @click="errorMessage = null">✕</button>
        </div>

        <!-- Split Image Comparison Panels -->
        <div class="studio__panels">
          <!-- Left: Original Image Panel -->
          <div class="image-panel">
            <div class="image-panel__header">
              <div class="panel-tag">
                <span class="panel-tag__indicator source" />
                <h4>Original Image</h4>
              </div>
              <span class="image-panel__badge" v-if="uploadMeta">
                {{ uploadMeta.dimensions }}
              </span>
            </div>
            <div class="image-panel__body">
              <img :src="originalPreview" alt="Original source" />
            </div>
            <div class="image-panel__footer" v-if="originalPreview">
              <button class="btn-subtle" @click="downloadOriginal">
                <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                  <path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4" />
                  <polyline points="7 10 12 15 17 10" />
                  <line x1="12" y1="15" x2="12" y2="3" />
                </svg>
                Download Original
              </button>
            </div>
          </div>

          <!-- Right: Processed Image Panel with Facebook-Style Skeleton Loading -->
          <div class="image-panel">
            <div class="image-panel__header">
              <div class="panel-tag">
                <span class="panel-tag__indicator" :class="{ processed: processedPreview, pending: !processedPreview }" />
                <h4>Processed Result</h4>
              </div>
              <span class="image-panel__badge active" v-if="analysisData && analysisData['Processed Dimensions']">
                {{ analysisData['Processed Dimensions'] }}
              </span>
              <span class="image-panel__badge muted" v-else-if="isProcessing">
                Computing...
              </span>
              <span class="image-panel__badge muted" v-else>
                Unprocessed
              </span>
            </div>

            <div class="image-panel__body">
              <!-- Real loading skeleton during processing -->
              <ImageSkeleton
                v-if="isProcessing"
                height="340px"
                :label="`Applying ${selectedTask?.title || 'algorithm'}...`"
              />

              <!-- Actual processed image when done -->
              <img
                v-else-if="processedPreview"
                :src="processedPreview"
                alt="Processed output"
              />

              <!-- Idle placeholder -->
              <div v-else class="image-panel__empty">
                <div class="empty-icon">⚡</div>
                <h5>Ready to Process</h5>
                <p>Configure parameters below and click Apply.</p>
              </div>
            </div>

            <div class="image-panel__footer" v-if="processedPreview">
              <button class="btn-subtle primary" @click="downloadProcessed">
                <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                  <path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4" />
                  <polyline points="7 10 12 15 17 10" />
                  <line x1="12" y1="15" x2="12" y2="3" />
                </svg>
                Download Processed
              </button>
              <button class="btn-subtle" @click="generatePdf" :disabled="isGeneratingPdf">
                <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                  <path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z" />
                  <polyline points="14 2 14 8 20 8" />
                  <line x1="16" y1="13" x2="8" y2="13" />
                  <line x1="16" y1="17" x2="8" y2="17" />
                </svg>
                {{ isGeneratingPdf ? 'Generating PDF...' : 'PDF Report' }}
              </button>
            </div>
          </div>
        </div>

        <section v-if="Object.keys(intermediateImages).length || histogramData" class="analysis-panel process-stages">
          <div class="analysis-panel__header"><h4>Processing Stages</h4></div>
          <div v-if="histogramData" class="histogram-view">
            <strong>Original grayscale histogram</strong>
            <div class="histogram-bars" role="img" aria-label="Original grayscale intensity histogram">
              <span v-for="(count, index) in histogramData" :key="index" :style="{ height: `${Math.max(2, count / histogramMax * 100)}%` }" />
            </div>
            <div class="histogram-axis"><span>0 (black)</span><span>255 (white)</span></div>
          </div>
          <div v-if="Object.keys(intermediateImages).length" class="stages-grid">
            <div v-for="(image, label) in intermediateImages" :key="label" class="stage-image">
              <strong>{{ label }}</strong><img :src="`data:image/png;base64,${image}`" :alt="label" />
            </div>
          </div>
        </section>

        <!-- Dedicated Settings Panel -->
        <section v-if="selectedTask" class="settings-panel">
          <div class="settings-panel__header">
            <div class="task-info">
              <span class="task-info__icon">{{ selectedTask.icon }}</span>
              <div>
                <span class="task-info__num">TASK {{ String(selectedTask.id).padStart(2, '0') }}</span>
                <h3 class="task-info__title">{{ selectedTask.title }}</h3>
              </div>
            </div>
            <div class="formula-chip">
              <code>{{ selectedTask.formula }}</code>
            </div>
          </div>

          <p class="settings-panel__desc">{{ selectedTask.description }}</p>

          <!-- Parameters Form -->
          <div class="settings-panel__params" v-if="selectedTask.parameters && selectedTask.parameters.length">
            <div
              v-for="param in selectedTask.parameters"
              :key="param.name"
              class="param-group"
            >
              <div class="param-header">
                <label class="param-label">{{ param.label || param.name }}</label>
                <span v-if="param.type === 'range'" class="param-badge">
                  {{ paramValues[param.name] }}
                </span>
              </div>

              <!-- Select Dropdown -->
              <select
                v-if="param.type === 'select'"
                v-model="paramValues[param.name]"
                class="param-select"
                @change="onParamChange(param.name)"
              >
                <option v-for="opt in param.options" :key="opt" :value="opt">
                  {{ opt }}
                </option>
              </select>

              <!-- Slider Range -->
              <div v-else-if="param.type === 'range'" class="param-range-wrap">
                <input
                  type="range"
                  :min="param.min"
                  :max="param.max"
                  :step="param.step"
                  v-model.number="paramValues[param.name]"
                  class="param-slider"
                />
              </div>

              <!-- Number Input -->
              <input
                v-else
                type="number"
                :min="param.min"
                :max="param.max"
                :step="param.step"
                v-model.number="paramValues[param.name]"
                class="param-input"
              />
            </div>
          </div>

          <div class="settings-panel__actions">
            <button
              class="btn btn--primary btn--apply"
              @click="applyProcessing"
              :disabled="isProcessing"
            >
              <svg v-if="isProcessing" class="spinner" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                <circle cx="12" cy="12" r="10" stroke-dasharray="32" stroke-dashoffset="12" />
              </svg>
              <span>{{ isProcessing ? 'Processing in Python...' : 'Apply to Image' }}</span>
            </button>
          </div>
        </section>

        <!-- PDF Generation Skeleton (while waiting for Matplotlib report) -->
        <PdfReportSkeleton v-if="isGeneratingPdf" />

        <!-- 10. Real Result Analysis -->
        <section v-if="analysisData && !isProcessing" class="analysis-panel">
          <div class="analysis-panel__header">
            <h4>Measured Result Analysis</h4>
            <span class="analysis-timestamp">Computed by Python Core</span>
          </div>

          <div class="analysis-grid">
            <div
              v-for="(val, key) in analysisData"
              :key="key"
              class="analysis-stat"
            >
              <span class="analysis-stat__key">{{ key }}</span>
              <span class="analysis-stat__value">{{ val }}</span>
            </div>
          </div>
        </section>
      </main>
    </div>
  </div>
</template>

<script setup>
import { ref, reactive, computed, onMounted } from 'vue'
import { useRoute } from 'vue-router'
import { tasks } from '../data/tasks.js'
import ImageSkeleton from '../components/skeletons/ImageSkeleton.vue'
import PdfReportSkeleton from '../components/skeletons/PdfReportSkeleton.vue'

const route = useRoute()

// State
const imageUploaded = ref(false)
const isDragging = ref(false)
const fileInput = ref(null)
const uploadedFile = ref(null)
const uploadMeta = ref(null)

const originalPreview = ref(null)
const processedPreview = ref(null)
const lastResultId = ref(null)

const selectedTask = ref(null)
const isProcessing = ref(false)
const isGeneratingPdf = ref(false)
const errorMessage = ref(null)
const analysisData = ref(null)
const intermediateImages = ref({})
const histogramData = ref(null)
const histogramMax = computed(() => Math.max(1, ...(histogramData.value || [])))
const paramValues = reactive({})

// Initialize on mount
onMounted(() => {
  if (tasks.length > 0) {
    const requestedId = Number(route.query.task)
    const matched = tasks.find(t => t.id === requestedId)
    selectTask(matched || tasks[0])
  }
})

async function loadSampleImage() {
  try {
    const res = await fetch('/demos/degraded_shapes_sample.png')
    const blob = await res.blob()
    const file = new File([blob], 'degraded_shapes_sample.png', { type: 'image/png' })
    await uploadImage(file)
  } catch (err) {
    console.error('Sample load failed:', err)
    errorMessage.value = 'Could not load built-in sample image.'
  }
}

// File handling
function handleDrop(e) {
  isDragging.value = false
  const file = e.dataTransfer.files[0]
  if (file && file.type.startsWith('image/')) {
    uploadImage(file)
  }
}

function handleFileSelect(e) {
  const file = e.target.files[0]
  if (file) {
    uploadImage(file)
  }
}

async function uploadImage(file) {
  errorMessage.value = null
  uploadedFile.value = file

  // Create local preview immediately
  const reader = new FileReader()
  reader.onload = (e) => {
    originalPreview.value = e.target.result
    imageUploaded.value = true
  }
  reader.readAsDataURL(file)

  // Verify and inspect image dimensions via API
  try {
    const formData = new FormData()
    formData.append('file', file)
    const res = await fetch('/api/upload', {
      method: 'POST',
      body: formData
    })
    if (res.ok) {
      uploadMeta.value = await res.json()
    }
  } catch (err) {
    console.warn('API /api/upload warning:', err)
  }
}

function selectTask(task) {
  selectedTask.value = task
  processedPreview.value = null
  analysisData.value = null
  intermediateImages.value = {}
  histogramData.value = null
  errorMessage.value = null

  // Initialize parameters with default values
  if (task.parameters) {
    task.parameters.forEach(p => {
      paramValues[p.name] = p.default
    })
  }
}

function onParamChange(paramName) {
  // If task 2 operation changes, automatically adjust default value to standard
  if (selectedTask.value?.id === 2 && paramName === 'operation') {
    const op = paramValues['operation']
    if (op === 'Addition') paramValues['value'] = 80
    else if (op === 'Subtraction') paramValues['value'] = 50
    else if (op === 'Multiplication') paramValues['value'] = 1.5
    else if (op === 'Division') paramValues['value'] = 2
  }
}

// Processing Execution
async function applyProcessing() {
  if (!selectedTask.value || !uploadedFile.value || isProcessing.value) return

  isProcessing.value = true
  errorMessage.value = null
  processedPreview.value = null
  analysisData.value = null
  intermediateImages.value = {}
  histogramData.value = null

  try {
    const formData = new FormData()
    formData.append('file', uploadedFile.value)

    const params = {}
    if (selectedTask.value.parameters) {
      selectedTask.value.parameters.forEach(p => {
        params[p.name] = paramValues[p.name]
      })
    }
    formData.append('params', JSON.stringify(params))

    const response = await fetch(`/api/process/${selectedTask.value.id}`, {
      method: 'POST',
      body: formData
    })

    if (!response.ok) {
      const errData = await response.json().catch(() => ({}))
      throw new Error(errData.detail || `Processing failed (HTTP ${response.status})`)
    }

    const data = await response.json()
    processedPreview.value = `data:image/png;base64,${data.image}`
    analysisData.value = data.analysis
    intermediateImages.value = data.intermediate_images || {}
    histogramData.value = data.histogram || null
    lastResultId.value = data.result_id
  } catch (err) {
    console.error('Processing error:', err)
    errorMessage.value = err.message || 'Processing failed. Make sure the FastAPI backend is running.'
  } finally {
    isProcessing.value = false
  }
}

// Downloads & Exports
function downloadOriginal() {
  if (!originalPreview.value) return
  const link = document.createElement('a')
  link.href = originalPreview.value
  link.download = `pixel_lab_original_${uploadedFile.value?.name || 'source.png'}`
  link.click()
}

function downloadProcessed() {
  if (!processedPreview.value) return
  const link = document.createElement('a')
  link.href = processedPreview.value
  link.download = `pixel_lab_task_${String(selectedTask.value.id).padStart(2, '0')}_${selectedTask.value.slug}.png`
  link.click()
}

async function generatePdf() {
  if (!lastResultId.value || isGeneratingPdf.value) return
  isGeneratingPdf.value = true
  errorMessage.value = null

  try {
    const formData = new FormData()
    formData.append('result_id', lastResultId.value)

    const response = await fetch('/api/reports/pdf', {
      method: 'POST',
      body: formData
    })

    if (!response.ok) throw new Error('PDF Report generation failed')

    const blob = await response.blob()
    const url = window.URL.createObjectURL(blob)
    const link = document.createElement('a')
    link.href = url
    link.download = `pixel_lab_task_${String(selectedTask.value.id).padStart(2, '0')}_report.pdf`
    link.click()
    window.URL.revokeObjectURL(url)
  } catch (err) {
    console.error('PDF error:', err)
    errorMessage.value = 'Failed to generate PDF Report. Ensure backend is running.'
  } finally {
    isGeneratingPdf.value = false
  }
}

function resetWorkspace() {
  imageUploaded.value = false
  originalPreview.value = null
  processedPreview.value = null
  analysisData.value = null
  intermediateImages.value = {}
  histogramData.value = null
  errorMessage.value = null
  uploadedFile.value = null
  uploadMeta.value = null
  lastResultId.value = null
}
</script>

<style scoped>
.studio {
  min-height: calc(100vh - var(--nav-height));
  background-color: var(--bg-primary);
  color: var(--text-primary);
}

/* ── Upload Screen ────────────────────────────────────── */
.studio__upload {
  display: flex;
  align-items: center;
  justify-content: center;
  min-height: calc(100vh - var(--nav-height));
  padding: var(--space-8);
}

.upload-wrapper {
  width: 100%;
  max-width: 580px;
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: var(--space-4);
}

.sample-btn {
  padding: var(--space-2) var(--space-4);
  font-size: var(--fs-xs);
  color: var(--accent);
  background: var(--accent-muted);
  border: 1px solid var(--border-primary);
  border-radius: var(--radius-full);
  cursor: pointer;
  transition: all var(--transition-fast);
}

.sample-btn:hover {
  background: var(--accent);
  color: var(--text-inverse);
}

.upload-area {
  position: relative;
  width: 100%;
  max-width: 580px;
  padding: var(--space-16) var(--space-8);
  text-align: center;
  border: 2px dashed var(--border-primary);
  border-radius: var(--radius-xl);
  background: var(--surface);
  box-shadow: var(--shadow-lg);
  transition: all var(--transition-base);
}

.upload-area.dragging {
  border-color: var(--accent);
  background: var(--accent-muted);
  transform: scale(1.01);
}

.upload-area__icon {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  width: 72px;
  height: 72px;
  border-radius: var(--radius-full);
  background: var(--accent-muted);
  color: var(--accent);
  margin-bottom: var(--space-4);
}

.upload-area__title {
  font-size: var(--fs-2xl);
  margin-bottom: var(--space-2);
}

.upload-area__text {
  font-size: var(--fs-md);
  color: var(--text-tertiary);
  margin-bottom: var(--space-6);
}

.upload-area__input {
  position: absolute;
  inset: 0;
  opacity: 0;
  cursor: pointer;
  z-index: 10;
}

.upload-area__meta {
  display: flex;
  flex-direction: column;
  gap: var(--space-1);
  margin-top: var(--space-6);
  font-size: var(--fs-xs);
  color: var(--text-tertiary);
}

/* ── Workspace ────────────────────────────────────────── */
.studio__workspace {
  display: flex;
  min-height: calc(100vh - var(--nav-height));
}

/* ── Sidebar ──────────────────────────────────────────── */
.studio__sidebar {
  width: 250px;
  flex-shrink: 0;
  padding: var(--space-6) var(--space-3);
  border-right: 1px solid var(--border-primary);
  background: var(--bg-secondary);
  display: flex;
  flex-direction: column;
}

.sidebar__header {
  padding: 0 var(--space-3) var(--space-3);
}

.sidebar__label {
  font-size: var(--fs-xs);
  font-weight: var(--fw-semibold);
  letter-spacing: var(--ls-wider);
  color: var(--text-tertiary);
}

.sidebar__list {
  display: flex;
  flex-direction: column;
  gap: var(--space-1);
  flex: 1;
  overflow-y: auto;
}

.sidebar__task {
  display: flex;
  align-items: center;
  gap: var(--space-3);
  padding: var(--space-3) var(--space-3);
  font-size: var(--fs-sm);
  color: var(--text-secondary);
  border-radius: var(--radius-md);
  border: 1px solid transparent;
  background: transparent;
  cursor: pointer;
  transition: all var(--transition-fast);
  text-align: left;
}

.sidebar__task:hover {
  background: var(--surface-hover);
  color: var(--text-primary);
}

.sidebar__task.active {
  background: var(--surface);
  border-color: var(--border-primary);
  color: var(--accent);
  font-weight: var(--fw-semibold);
  box-shadow: var(--shadow-sm);
}

.sidebar__task-num {
  font-size: var(--fs-xs);
  font-family: var(--font-mono);
  color: var(--text-tertiary);
}

.sidebar__task.active .sidebar__task-num {
  color: var(--accent);
}

.sidebar__task-icon {
  font-size: var(--fs-md);
}

.sidebar__task-name {
  flex: 1;
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}

.sidebar__footer {
  padding-top: var(--space-4);
  border-top: 1px solid var(--border-primary);
  margin-top: var(--space-4);
}

.sidebar__reset-btn {
  display: flex;
  align-items: center;
  gap: var(--space-2);
  width: 100%;
  padding: var(--space-2) var(--space-3);
  font-size: var(--fs-xs);
  font-weight: var(--fw-medium);
  color: var(--text-tertiary);
  background: transparent;
  border-radius: var(--radius-sm);
  cursor: pointer;
  transition: all var(--transition-fast);
}

.sidebar__reset-btn:hover {
  color: var(--accent);
  background: var(--surface-hover);
}

/* ── Main Workspace ──────────────────────────────────── */
.studio__main {
  flex: 1;
  padding: var(--space-6) var(--space-8);
  display: flex;
  flex-direction: column;
  gap: var(--space-6);
  overflow-y: auto;
}

/* ── Error Banner ─────────────────────────────────────── */
.error-banner {
  display: flex;
  align-items: center;
  gap: var(--space-3);
  padding: var(--space-3) var(--space-4);
  background: rgba(239, 68, 68, 0.15);
  border: 1px solid rgba(239, 68, 68, 0.3);
  border-radius: var(--radius-md);
  color: #F87171;
  font-size: var(--fs-sm);
}

.error-banner__close {
  margin-left: auto;
  cursor: pointer;
  background: none;
  border: none;
  color: inherit;
}

/* ── Panels ───────────────────────────────────────────── */
.studio__panels {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: var(--space-6);
}

.image-panel {
  background: var(--surface);
  border: 1px solid var(--border-primary);
  border-radius: var(--radius-lg);
  overflow: hidden;
  display: flex;
  flex-direction: column;
  box-shadow: var(--shadow-card);
}

.image-panel__header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: var(--space-3) var(--space-4);
  border-bottom: 1px solid var(--border-primary);
  background: var(--bg-secondary);
}

.panel-tag {
  display: flex;
  align-items: center;
  gap: var(--space-2);
}

.panel-tag h4 {
  font-size: var(--fs-sm);
  font-weight: var(--fw-semibold);
  margin: 0;
}

.panel-tag__indicator {
  width: 8px;
  height: 8px;
  border-radius: var(--radius-full);
}

.panel-tag__indicator.source { background: #38BDF8; }
.panel-tag__indicator.processed { background: #10B981; }
.panel-tag__indicator.pending { background: #64748B; }

.image-panel__badge {
  font-size: var(--fs-xs);
  font-family: var(--font-mono);
  padding: 2px var(--space-2);
  background: var(--bg-tertiary);
  color: var(--text-secondary);
  border-radius: var(--radius-sm);
}

.image-panel__badge.active {
  background: var(--accent-muted);
  color: var(--accent);
}

.image-panel__body {
  padding: var(--space-4);
  display: flex;
  align-items: center;
  justify-content: center;
  min-height: 340px;
  background: var(--bg-primary);
}

.image-panel__body img {
  max-width: 100%;
  max-height: 420px;
  object-fit: contain;
  border-radius: var(--radius-sm);
  box-shadow: var(--shadow-sm);
}

.image-panel__empty {
  text-align: center;
  color: var(--text-tertiary);
}

.empty-icon {
  font-size: 2rem;
  margin-bottom: var(--space-2);
  opacity: 0.5;
}

.image-panel__empty h5 {
  font-size: var(--fs-base);
  color: var(--text-secondary);
  margin-bottom: var(--space-1);
}

.image-panel__empty p {
  font-size: var(--fs-xs);
}

.image-panel__footer {
  display: flex;
  align-items: center;
  justify-content: flex-end;
  gap: var(--space-2);
  padding: var(--space-2) var(--space-4);
  border-top: 1px solid var(--border-primary);
  background: var(--bg-secondary);
}

.btn-subtle {
  display: inline-flex;
  align-items: center;
  gap: var(--space-2);
  padding: var(--space-1) var(--space-3);
  font-size: var(--fs-xs);
  font-weight: var(--fw-medium);
  color: var(--text-secondary);
  background: transparent;
  border: 1px solid var(--border-primary);
  border-radius: var(--radius-sm);
  cursor: pointer;
  transition: all var(--transition-fast);
}

.btn-subtle:hover {
  background: var(--surface-hover);
  color: var(--text-primary);
  border-color: var(--border-secondary);
}

.btn-subtle.primary {
  background: var(--accent-muted);
  color: var(--accent);
  border-color: transparent;
}

.btn-subtle.primary:hover {
  background: var(--accent);
  color: var(--text-inverse);
}

/* ── Settings Panel ───────────────────────────────────── */
.settings-panel {
  background: var(--surface);
  border: 1px solid var(--border-primary);
  border-radius: var(--radius-lg);
  padding: var(--space-6);
  box-shadow: var(--shadow-card);
}

.settings-panel__header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: var(--space-3);
  flex-wrap: wrap;
  gap: var(--space-3);
}

.task-info {
  display: flex;
  align-items: center;
  gap: var(--space-3);
}

.task-info__icon {
  font-size: var(--fs-2xl);
}

.task-info__num {
  font-size: var(--fs-xs);
  font-family: var(--font-mono);
  color: var(--accent);
  letter-spacing: var(--ls-wider);
}

.task-info__title {
  font-size: var(--fs-lg);
  margin: 0;
}

.formula-chip {
  padding: var(--space-1) var(--space-3);
  background: var(--bg-secondary);
  border: 1px solid var(--border-primary);
  border-radius: var(--radius-sm);
}

.formula-chip code {
  font-size: var(--fs-xs);
  color: var(--accent);
  background: none;
  padding: 0;
}

.settings-panel__desc {
  font-size: var(--fs-sm);
  color: var(--text-secondary);
  margin-bottom: var(--space-6);
  line-height: var(--lh-normal);
}

.settings-panel__params {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(240px, 1fr));
  gap: var(--space-4);
  margin-bottom: var(--space-6);
  padding: var(--space-4);
  background: var(--bg-secondary);
  border-radius: var(--radius-md);
}

.param-group {
  display: flex;
  flex-direction: column;
  gap: var(--space-2);
}

.param-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.param-label {
  font-size: var(--fs-xs);
  font-weight: var(--fw-semibold);
  color: var(--text-secondary);
  text-transform: uppercase;
  letter-spacing: var(--ls-wide);
}

.param-badge {
  font-size: var(--fs-xs);
  font-family: var(--font-mono);
  font-weight: var(--fw-bold);
  color: var(--accent);
}

.param-select,
.param-input {
  padding: var(--space-2) var(--space-3);
  background: var(--surface);
  border: 1px solid var(--border-primary);
  border-radius: var(--radius-sm);
  color: var(--text-primary);
  font-size: var(--fs-sm);
}

.param-slider {
  width: 100%;
  accent-color: var(--accent);
  cursor: pointer;
}

.settings-panel__actions {
  display: flex;
  justify-content: flex-end;
}

.btn--apply {
  min-width: 200px;
}

/* ── Result Analysis Panel ────────────────────────────── */
.analysis-panel {
  background: var(--surface);
  border: 1px solid var(--border-primary);
  border-radius: var(--radius-lg);
  padding: var(--space-6);
  box-shadow: var(--shadow-card);
}

.process-stages { display: flex; flex-direction: column; gap: var(--space-4); }
.stages-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(220px, 1fr)); gap: var(--space-4); }
.histogram-view, .stage-image { width: 100%; }
.histogram-view strong, .stage-image strong { display: block; margin-bottom: var(--space-2); font-size: var(--fs-sm); }
.histogram-bars { height: 150px; display: flex; align-items: end; gap: 2px; padding: var(--space-2); background: var(--bg-secondary); border-radius: var(--radius-sm); }
.histogram-bars span { flex: 1; min-width: 1px; background: var(--accent); border-radius: 2px 2px 0 0; }
.histogram-axis { display: flex; justify-content: space-between; color: var(--text-tertiary); font-size: var(--fs-xs); margin-top: var(--space-1); }
.stage-image img { display: block; max-width: min(100%, 520px); max-height: 320px; object-fit: contain; border-radius: var(--radius-sm); }

.analysis-panel__header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: var(--space-4);
  padding-bottom: var(--space-3);
  border-bottom: 1px solid var(--border-primary);
}

.analysis-panel__header h4 {
  font-size: var(--fs-base);
  margin: 0;
}

.analysis-timestamp {
  font-size: var(--fs-xs);
  color: var(--text-tertiary);
}

.analysis-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(220px, 1fr));
  gap: var(--space-3);
}

.analysis-stat {
  padding: var(--space-3) var(--space-4);
  background: var(--bg-secondary);
  border-radius: var(--radius-md);
  border: 1px solid var(--border-primary);
  display: flex;
  flex-direction: column;
  gap: 2px;
}

.analysis-stat__key {
  font-size: var(--fs-xs);
  font-weight: var(--fw-medium);
  color: var(--text-tertiary);
}

.analysis-stat__value {
  font-size: var(--fs-sm);
  font-weight: var(--fw-semibold);
  font-family: var(--font-mono);
  color: var(--text-primary);
}

/* ── Spinner animation ────────────────────────────────── */
.spinner {
  animation: spin 1s linear infinite;
}

@keyframes spin {
  100% { transform: rotate(360deg); }
}

/* ── Responsive ───────────────────────────────────────── */
@media (max-width: 900px) {
  .studio__workspace {
    flex-direction: column;
  }

  .studio__sidebar {
    width: 100%;
    border-right: none;
    border-bottom: 1px solid var(--border-primary);
  }

  .sidebar__list {
    flex-direction: row;
    overflow-x: auto;
  }

  .sidebar__task {
    flex-shrink: 0;
  }

  .studio__panels {
    grid-template-columns: 1fr;
  }
}
</style>
