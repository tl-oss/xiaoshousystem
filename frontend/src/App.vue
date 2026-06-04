<template>
  <div id="app">
    <el-container style="height: 100vh;">
      <el-header style="background: linear-gradient(135deg, #4CAF50, #45a049); color: white; padding: 0 30px; display: flex; align-items: center; box-shadow: 0 2px 8px rgba(0,0,0,0.1);">
        <h1 style="margin: 0; font-size: 22px; font-weight: 500;">🌾 农产品销售分析可视化系统</h1>
      </el-header>
      <el-container>
        <el-aside width="220px" style="background-color: #2c3e50;">
          <el-menu
            router
            style="background-color: #2c3e50; color: white; border: none;"
            active-text-color="#4CAF50"
            :default-active="$route.path">
            <el-menu-item index="/">
              <i class="el-icon-s-data"></i>
              <span slot="title">数据总览</span>
            </el-menu-item>
            <el-menu-item index="/products">
              <i class="el-icon-goods"></i>
              <span slot="title">产品销售对比</span>
            </el-menu-item>
            <el-menu-item index="/trend">
              <i class="el-icon-line-graph"></i>
              <span slot="title">销售趋势</span>
            </el-menu-item>
            <el-menu-item index="/regions">
              <i class="el-icon-location"></i>
              <span slot="title">地区销售统计</span>
            </el-menu-item>
            <el-menu-item index="/category">
              <i class="el-icon-menu"></i>
              <span slot="title">类别销售分析</span>
            </el-menu-item>
            <el-menu-item index="/report">
              <i class="el-icon-document"></i>
              <span slot="title">可视化报告</span>
            </el-menu-item>
            <el-menu-item index="/import">
              <i class="el-icon-upload2"></i>
              <span slot="title">数据导入</span>
            </el-menu-item>
          </el-menu>
        </el-aside>
        <el-main style="background-color: #f5f7fa; overflow-y: auto;">
          <router-view />
        </el-main>
      </el-container>
    </el-container>
  </div>
</template>

<script>
export default {
  name: 'App'
}
</script>

<style>
* {
  margin: 0;
  padding: 0;
  box-sizing: border-box;
}

body {
  font-family: 'Microsoft YaHei', sans-serif;
}

.el-menu-item {
  color: white !important;
}

.el-menu-item:hover {
  background-color: #34495e !important;
}

.el-menu-item.is-active {
  background-color: #4CAF50 !important;
  color: white !important;
}
</style>
