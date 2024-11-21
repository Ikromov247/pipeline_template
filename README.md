Refer to this repository when developing deployment workflows for other projects. 
You can add more workflow files if you want to test different deployment types.

As of November 2024, it is only for rollback. 

> I won't be focusing on syntax here except when it is important to understand the deployment logic. 

<h2> Rollback </h2>

 ![Rollback flowchart](assets/img/rollback_flowchart.png)

<p>The underlying purpose of rollback deployment is to minimize deployment downtimes. It achieves this by testing the new container before deploying and 
backing up the previous container for rollback. </p>

<p>Normally, this kind of deployment is done with two machines: one for testing the deployment, and another for production. They switch places based on deployment success. </p>

<p>However, we only have one machine for deployment and production, which introduces complications. 
First complication is that when docker compose builds containers from the same compose file, it reuses and replaces the ancestor image, which might impact the old container. 
</p>

<p>Second, our containers need to have a consistent name and port to communicate with other containers. I worked around the name conflict by appending container name with "_test"
in the compose file. For example, if the container in production is "model_api", during deployment it will be "model_api_test".
 After the new container passes the tests, the old container is removed, and the new container is deployed with old container's name. </p>

 <p>Third problem is port conflict. I wanted to apply the same solution as with name conflict, but I could not find a neat way to change a container's port. 
 So, I stop the old container right before I start the new container to free up the port. After this, I run the tests, and proceed based on the results.</p>

 <p>When the new container passes the tests, the old container is removed, and the new container is renamed. If the tests fail, then the new container is removed, and the old container is redeployed using its backup image. 
I create this backup image using 

`docker commit container_name container_name_backup` 

since it preserves the environment variables. For redeploying the old container in case of test failure, I use docker compose with backup image as its base: 

`docker compose -f docker-compose.base.yml -f docker-compose.override.image.yml up -d`
</p>
