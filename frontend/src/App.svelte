<script>
import Router from 'svelte-spa-router'
import Home from "./routes/Home.svelte"
import Detail from "./routes/Detail.svelte"
import QuestionCreate from "./routes/QuestionCreate.svelte"
import Navigation from './components/Navigation.svelte';

// "/" 주소에 매핑되는 컴포넌트로 <Home /> 등록
const routes={
  '/':Home,
  '/detail/:question_id':Detail, //가변적인값 :question_id
  '/question-create' :QuestionCreate,
}
</script>
<Navigation />
<Router {routes}/>  