<template>
    <div class="page-container">
    <!-- 统计卡片 -->
    <el-row :gutter="20" class="stat-row">
      <el-col :xs="12" :sm="6" v-for="item in statCards" :key="item.label">
        <div class="stat-card" :style="{ '--card-from': item.from, '--card-to': item.to }">
          <div class="stat-label">{{ item.label }}</div>
          <div class="stat-value">{{ item.value }}</div>
          <el-icon :size="40" style="position:absolute;right:20px;top:20px;opacity:0.3">
            <component :is="item.icon" />
          </el-icon>
        </div>
      </el-col>
    </el-row>

    <!-- 图表区域 -->
    <el-row :gutter="20" style="margin-top:20px">
      <el-col :xs="24" :md="12">
        <div class="chart-card">
          <div class="chart-title">分类图书统计</div>
          <div ref="pieRef" style="height:320px"></div>
        </div>
      </el-col>
      <el-col :xs="24" :md="12">
        <div class="chart-card">
          <div class="chart-title">借阅趋势(近12月)</div>
          <div ref="lineRef" style="height:320px"></div>
        </div>
      </el-col>
    </el-row>

    <!-- 热门图书 -->
    <el-row :gutter="20">
      <el-col :span="24">
        <div class="chart-card">
          <div class="chart-title">热门图书 Top10</div>
          <div ref="barRef" style="height:360px"></div>
        </div>
      </el-col>
    </el-row>

    </div>
</template>

<script setup>
/**
 * 管理员首页 - 数据统计仪表盘
 * 展示统计卡片和 ECharts 图表
 */
import { ref, reactive, onUnmounted, onMounted } from 'vue';
import * as echarts from "echarts"
import { getDashboardStats, getCategoryChart, getBorrowTrend, getHotBooks } from '@/api';

const pieRef = ref(null)
const lineRef = ref(null)
const barRef = ref(null)
let charts = []

const statCards = ref([
  { label: '图书总数', value: 0, icon: 'Notebook', from: '#667eea', to: '#764ba2' },
  { label: '读者总数', value: 0, icon: 'User', from: '#f093fb', to: '#f5576c' },
  { label: '在借数量', value: 0, icon: 'Switch', from: '#4facfe', to: '#00f2fe' },
  { label: '超期数量', value: 0, icon: 'Warning', from: '#fa709a', to: '#fee140' },
])

/** 初始化图表 */
function initChart(el, option) {
  const chart = echarts.init(el)
  chart.setOption(option)
  charts.push(chart)
  return chart
}

/** 加载统计数据 */
const loadStats = async ()=> {
    const res = await getDashboardStats()
    const d = res
    statCards.value[0].value = d.book_count
    statCards.value[1].value = d.reader_count
    statCards.value[2].value = d.borrowing_count
    statCards.value[3].value = d.overdue_count
}

/** 加载分类饼图 */
const loadPie = async () => {
      const res = await getCategoryChart()
  initChart(pieRef.value, {
    tooltip: { trigger: 'item', formatter: '{b}: {c} ({d}%)' },
    legend: { bottom: 0, type: 'scroll' },
    color: ['#667eea', '#f093fb', '#4facfe', '#fa709a', '#43e97b', '#fa8231', '#a18cd1', '#fbc2eb'],
    series: [{
      type: 'pie', radius: ['40%', '65%'], center: ['50%', '45%'],
      itemStyle: { borderRadius: 8, borderColor: '#fff', borderWidth: 2 },
      label: { show: true, formatter: '{b}\n{d}%' },
      data: res,
    }],
  })

}

/** 加载借阅趋势折线图 */
const loadLine = async() => {
    const res = await getBorrowTrend()
    console.log(res, "xxxxx")
    initChart(lineRef.value, {
        tooltip: { trigger: 'axis' },
        grid: { left: 40, right: 20, top: 20, bottom: 30 },
        xAxis: { type: 'category', data: res.months, axisLabel: { rotate: 30 } },
        yAxis: { type: 'value', minInterval: 1 },
        series: [{
        type: 'line', data: res.counts, smooth: true,
        areaStyle: { color: new echarts.graphic.LinearGradient(0, 0, 0, 1, [
            { offset: 0, color: 'rgba(102,126,234,0.4)' },
            { offset: 1, color: 'rgba(102,126,234,0.05)' },
        ])},
        lineStyle: { color: '#667eea', width: 3 },
        itemStyle: { color: '#667eea' },
        }],
    })
}

/** 加载热门图书柱状图 */
const loadBar = async() => {
  const res = await getHotBooks()
  initChart(barRef.value, {
    tooltip: { trigger: 'axis' },
    grid: { left: 40, right: 20, top: 20, bottom: 80 },
    xAxis: { type: 'category', data: res.titles, axisLabel: { rotate: 35, fontSize: 11 } },
    yAxis: { type: 'value', minInterval: 1 },
    series: [{
      type: 'bar', data: res.counts, barWidth: '50%',
      itemStyle: {
        borderRadius: [6, 6, 0, 0],
        color: new echarts.graphic.LinearGradient(0, 0, 0, 1, [
          { offset: 0, color: '#667eea' },
          { offset: 1, color: '#764ba2' },
        ]),
      },
    }],
  })
}


const handleResize = () => {
    charts.forEach(c => c.resize())
}
onUnmounted(() => {
  window.removeEventListener('resize', handleResize)
  charts.forEach(c => c.dispose())
})

onMounted(async () => {
  await loadStats()
  await loadPie()
  await loadLine()
  await loadBar()
  window.addEventListener('resize', handleResize)
})

</script>

<style scoped>
.stat-row { margin-bottom: 0; }
.stat-card { position: relative; overflow: hidden; }
</style>